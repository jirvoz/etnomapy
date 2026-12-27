"""Jazykové verze webu: z hotových českých stránek udělá stránky v dalším jazyce do web/<jazyk>/ podle slovníku překladů.

Texty se píšou jen česky (web_obsah.py, sporne_prehled.py, web_sablony/). Překlad je zvlášť v skripty/web_preklady/<jazyk>/*.po
(formát gettext, dá se otevřít třeba v Poeditu): msgid = český úsek stránky, msgstr = překlad. Úsek je text jednoho odstavce, nadpisu,
buňky nebo položky seznamu. Značky uvnitř něj jsou očíslované (<1>…</1>), v překladu můžou změnit pořadí, ale nesmějí chybět.
Když se český text změní, starý překlad přestane platit: na stránce zůstane čeština (lang="cs") a web.py nepřeložené úseky spočítá.
Obrázky, PDF a data mají jazykové verze společné, odkazy na ně vedou do složek české verze.

Doplnění slovníků po změně textů (spustit po web.py; nové úseky mají prázdný msgstr, zaniklé se odstraní):
    .venv/bin/python -I skripty/web_preklad.py en            # a pak přeložit prázdné msgstr a znovu web.py
    .venv/bin/python -I skripty/web_preklad.py en --kontrola   # jen vypíše, co chybí nebo nesedí

Nový jazyk: záznam v JAZYKY a složka skripty/web_preklady/<kód>/ se souborem spolecne.po (může být prázdný).
"""
from collections import Counter
from pathlib import Path
import html
import json
import posixpath
import re
import sys

ROOT = Path(__file__).resolve().parent.parent
SLOVNIKY = ROOT / "skripty/web_preklady"
WEB = ROOT / "web"
URL = "https://etnomapy.kosarky.cz"
MESICE_EN = ("January February March April May June July August September October November December").split()


def bez_pismen(t, cislo):
    """Text bez písmen: jen čísla v zápisu jazyka; mezery u % a měřítka, které patří k české typografii, se vynechají."""
    t = CISLO.sub(lambda m: cislo(m[0]), t.replace("\u00a0", " "))
    return re.sub(r"(?<=\d) %|\b(?<=1) (?=: \d)|(?<=1 :) (?=\d)", lambda m: m[0].strip(), t) if cislo is not str else t


def cislo_en(t):
    """1 240 000 -> 1,240,000; 0,6 -> 0.6; 27. 12. 2026 -> 27 December 2026"""
    if d := re.fullmatch(r"(\d+)\. (\d+)\. (\d{4})", t):
        return f"{d[1]} {MESICE_EN[int(d[2]) - 1]} {d[3]}"
    return t.replace(",", ".").replace(" ", ",")


# kód jazyka: jméno do přepínače, adresa licence CC BY a funkce, která přepíše čísla a data do zvyklostí jazyka
JAZYKY = {
    "cs": {"jmeno": "Česky", "deed": "deed.cs"},
    "en": {"jmeno": "English", "deed": "deed.en", "cislo": cislo_en},
}

RADKOVE = {"a", "strong", "em", "b", "i", "span", "sup", "sub"}
ATRIBUTY = ("alt", "title", "aria-label")
META = re.compile(r'(<meta (?:name="description"|property="og:(?:title|description)") content=")([^"]*)(")')
ZNACKA = re.compile(r"<!--.*?-->|<[^>]+>", re.S)
PISMENO = re.compile(r"[^\W\d_]")
DATUM = re.compile(r"\d+\. \d+\. \d{4}")
CISLO = re.compile(r"\d+\. \d+\. \d{4}|(?<![\w<{/])(?:\d{1,3}(?: \d{3})+(?!\d)|\d{1,3}(?!\d)(?:,\d+)?)")
# v těchto prvcích jsou počty a velikosti souborů, v patičce datum verze: v msgid jsou místo nich {1}, {2}…
S_CISLY = {"udaje": CISLO, "stahnout": CISLO, "pdf": CISLO, "cisla": CISLO, "pata": DATUM}
JS_TEXT = re.compile(r'\bT\("([^"]*)"\)')


def dostupne():
    """Jazyky, které mají složku se slovníkem."""
    return [j for j in JAZYKY if j != "cs" and (SLOVNIKY / j).is_dir()]


def uprav(t):
    return " ".join(t.replace("\u00a0", " ").replace("&nbsp;", " ").split())


# ----------------------------------------------------------------- slovníky .po

def nacti_po(soubor):
    """[(msgid, msgstr)] bez záhlaví."""
    zaznamy, ted = [], None
    for radek in soubor.read_text(encoding="utf-8").splitlines():
        if m := re.match(r'(msgid|msgstr) (".*")$', radek):
            if m[1] == "msgid":
                zaznamy.append(["", ""])
            ted = m[1] == "msgstr"
            zaznamy[-1][ted] += json.loads(m[2])
        elif radek.startswith('"'):
            zaznamy[-1][ted] += json.loads(radek)
    return [tuple(z) for z in zaznamy if z[0]]


def zapis_po(soubor, jazyk, zaznamy):
    def s(t):
        return json.dumps(t, ensure_ascii=False)
    hlava = f'msgid ""\nmsgstr ""\n"Content-Type: text/plain; charset=UTF-8\\n"\n"Content-Transfer-Encoding: 8bit\\n"\n"Language: {jazyk}\\n"\n'
    soubor.write_text(hlava + "".join(f"\nmsgid {s(a)}\nmsgstr {s(b)}\n" for a, b in zaznamy), encoding="utf-8")


def slovnik(jazyk):
    return {a: b for f in sorted((SLOVNIKY / jazyk).glob("*.po")) for a, b in nacti_po(f) if b}


def chyby_prekladu(cs, preklad):
    """Čím překlad nesedí s českým úsekem: chybějící nebo přebývající značky a čísla v závorkách."""
    znacky = [Counter(re.findall(r"</?\d+/?>|\{\d+\}", t)) for t in (cs, preklad)]
    zle = [f"{z}: {znacky[0][z]}× → {znacky[1][z]}×" for z in znacky[0] | znacky[1] if znacky[0][z] != znacky[1][z]]
    if re.search(r"<(?!/?\d+/?>)", preklad):
        zle.append("jiná značka než číslovaná")
    return zle


# ----------------------------------------------------------------- úseky stránky

class Prekladac:
    """Projde stránku po úsecích. Bez slovníku je jen sbírá (self.useky), se slovníkem vrací přeloženou stránku."""

    def __init__(self, jazyk, preklady=None):
        self.jazyk, self.preklady = jazyk, preklady
        self.cislo = JAZYKY[jazyk].get("cislo", str)
        self.useky, self.chybi = {}, {}      # slovníky místo množin drží pořadí na stránce

    def text(self, cs, s_cisly=None):
        """Přeloží holý text; vrací (text, je přeložený)."""
        if not PISMENO.search(re.sub(r"&\w+;|</?\d+/?>", "", cs)):
            return bez_pismen(cs, self.cislo), True
        cisla = []
        if s_cisly:
            cs = s_cisly.sub(lambda m: cisla.append(m[0]) or f"{{{len(cisla)}}}", cs)
        self.useky[cs] = None
        if self.preklady is None:
            return cs, True
        t = self.preklady.get(cs)
        if t is None:
            self.chybi[cs] = None
        t2 = re.sub(r"\{(\d+)\}", lambda m: self.cislo(cisla[int(m[1]) - 1]) if t else cisla[int(m[1]) - 1], t or cs) if cisla else t or cs
        return t2, t is not None

    def atributy(self, znacka, s_cisly=None):
        def nahrad(m):
            return f"{m[1]}{html.escape(self.text(uprav(html.unescape(m[2])), s_cisly)[0])}{m[3]}"
        return re.sub(rf'( (?:{"|".join(ATRIBUTY)})=")([^"]+)(")', nahrad, znacka)

    def usek(self, kusy, s_cisly):
        """Úsek = střídavě text a řádkové značky. Krajní značky a okraje bez písmen (číslo území, šipky) zůstanou mimo překlad."""
        kusy = [self.atributy(k, s_cisly) if k.startswith("<") else k for k in kusy]
        zac, kon = 0, len(kusy)
        pary, zasobnik = {}, []
        for i, k in enumerate(kusy):
            if k.startswith("</"):
                pary[i] = zasobnik.pop()
                pary[pary[i]] = i
            elif k.startswith("<"):
                zasobnik.append(i)

        def pismena(a, b):
            return any(PISMENO.search(html.unescape(k)) for k in kusy[a:b] if not k.startswith("<"))
        if not pismena(zac, kon):
            return "".join(k if k.startswith("<") else bez_pismen(k, self.cislo) for k in kusy)
        while True:      # odloupnout prázdné okraje a obal celého úseku
            if not kusy[zac].strip():
                zac += 1
            elif not kusy[kon - 1].strip():
                kon -= 1
            elif zac in pary and pary[zac] == kon - 1:
                zac, kon = zac + 1, kon - 1
            elif zac in pary and pary[zac] > zac and not pismena(zac, pary[zac]):
                zac = pary[zac] + 1
            elif kon - 1 in pary and pary[kon - 1] < kon - 1 and pary[kon - 1] >= zac and not pismena(pary[kon - 1], kon):
                kon = pary[kon - 1]
            else:
                break
        casti, i = [], zac      # odkazy těsně za sebou (nabídky) jsou samostatné úseky
        while i < kon:
            j = pary[i] + 1 if i in pary else i + 1
            if i not in pary and PISMENO.search(html.unescape(kusy[i])):
                break
            casti.append(kusy[i:j])
            i = j
        else:
            if len(casti) > 1:
                return "".join(kusy[:zac]) + "".join(self.usek(c, s_cisly) for c in casti) + "".join(kusy[kon:])
        cislo, znacky, cs = {}, {}, ""
        for i in range(zac, kon):
            k = kusy[i]
            if not k.startswith("<"):
                cs += k
            elif k.startswith("</"):
                cs += f"</{cislo[pary[i]]}>"
                znacky[f"</{cislo[pary[i]]}>"] = k
            else:
                cislo[i] = len(cislo) + 1
                cs += f"<{cislo[i]}>"
                znacky[f"<{cislo[i]}>"] = k
        cs = uprav(cs)
        # číslo a šipka u odkazu na sousední území, podíl barvy u strojového čtení map
        pred, cs, za = re.fullmatch(r"(← \d+ |\d+ (?=.* →$)|)(.*?)( →| \(0\.\d+\)|)", cs).groups()
        t, ok = self.text(cs, s_cisly)
        t = re.sub(r"</?\d+>", lambda m: znacky[m[0]], pred + t + za)
        if ok and self.preklady is not None:
            t = re.sub(r"(?<=\d) (?=(?:m|km|km²|MB|cm|mm)\b)", "\u00a0", t).replace(" –", "\u00a0–")
            t = re.sub(r"\b1:(?=\d)", "1:\u2060", t)
        elif not ok:
            t = f'<span lang="cs">{t}</span>'
        # mezery kolem úseku zachovat, stojí-li vedle odloupnutých značek
        kraj = "".join(kusy[:zac]), "".join(kusy[kon:])
        return kraj[0] + t + kraj[1]

    def stranka(self, s):
        """Přeloží celé HTML (kromě odkazů). Prvky s jiným lang než cs a skripty se nepřekládají."""
        s = META.sub(lambda m: m[1] + html.escape(self.text(uprav(html.unescape(m[2])))[0]) + m[3], s)
        ven, usek, bloky = [], [], []      # bloky = otevřené blokové prvky (jméno, cizí jazyk, s čísly)
        cizi, s_cisly = False, None

        def hotovo():
            if usek:
                ven.append("".join(usek) if cizi else self.usek(usek, s_cisly))
                usek.clear()
        hloubka = []
        konec = 0
        tokeny = []
        for m in ZNACKA.finditer(s):
            if m.start() > konec:
                tokeny.append(s[konec:m.start()])
            tokeny.append(m[0])
            konec = m.end()
        tokeny.append(s[konec:])
        i = 0
        while i < len(tokeny):
            t = tokeny[i]
            i += 1
            if not t.startswith("<"):
                usek.append(t)
                continue
            if t.startswith("<!"):
                hotovo()
                ven.append(t)
                continue
            jm = re.match(r"</?([a-zA-Z0-9]+)", t)[1].lower()
            if jm in RADKOVE and self.radkovy(tokeny, i - 1, jm, hloubka):
                usek.append(t)
                continue
            hotovo()
            if jm in ("script", "style") and not t.startswith("</"):
                ven.append(t)
                while not tokeny[i].startswith(f"</{jm}"):
                    ven.append(tokeny[i])
                    i += 1
                continue
            if t.startswith("</"):
                while bloky and bloky.pop()[0] != jm:
                    pass
            elif jm not in ("meta", "link", "img", "br", "input", "hr"):
                jazyk = re.search(r' lang="(\w+)"', t)
                bloky.append((jm, 'translate="no"' in t or ((jazyk[1] != "cs") if jazyk else cizi), S_CISLY.get((re.search(r' class="(\w+)"', t) or [0, ""])[1], s_cisly)))
            cizi, s_cisly = (bloky[-1][1], bloky[-1][2]) if bloky else (False, None)
            ven.append(t if cizi else self.atributy(t, s_cisly))
        hotovo()
        return "".join(ven)

    @staticmethod
    def radkovy(tokeny, i, jm, hloubka):
        """Řádková značka je součást úseku, jen když v ní není obrázek ani jiný blok (odkaz s náhledem mapy)."""
        if tokeny[i].startswith("</"):
            return hloubka.pop()
        uroven, j = 1, i + 1
        blok = bool(re.search(r' lang="|translate="no"|class="pdf"', tokeny[i]))
        while uroven:
            t = tokeny[j]
            if t.startswith("<"):
                j_jm = re.match(r"</?([a-zA-Z0-9]+)", t)[1].lower()
                if j_jm == jm:
                    uroven += -1 if t.startswith("</") else 1
                elif j_jm not in RADKOVE:
                    blok = True
            j += 1
        hloubka.append(not blok)
        return not blok


# ----------------------------------------------------------------- odkazy mezi verzemi

def koren_jazyka(jazyk):
    return "" if jazyk == "cs" else f"{jazyk}/"


def alternativy(adresa):
    """Odkazy na jazykové verze do <head>; jiným než českým čtenářům nabídnou vyhledávače angličtinu."""
    if not (jazyky := dostupne()):
        return ""
    verze = [(j, j) for j in ["cs"] + jazyky] + [("x-default", "en" if "en" in jazyky else "cs")]
    return "".join(f'\n<link rel="alternate" hreflang="{h}" href="{URL}/{koren_jazyka(j)}{adresa}">' for h, j in verze)


def prepinac(adresa, zde="cs"):
    """Odkazy na ostatní jazykové verze téže stránky do záhlaví."""
    odkazy = "".join(f'<a href="{posixpath.relpath("/" + koren_jazyka(j) + adresa, "/" + koren_jazyka(zde) + adresa)}/" hreflang="{j}" lang="{j}">'
                     f"{JAZYKY[j]['jmeno']}</a>" for j in ["cs"] + dostupne() if j != zde)
    return f'<p class="jazyky">{odkazy}</p>\n' if odkazy else ""


def odkazy(s, jazyk, adresa, stranky):
    """Odkazy na stránky webu vedou do jazykové verze, na soubory do složek české verze."""
    def jeden(u):
        if re.match(r"[a-z]+:|#|//", u):
            if u.startswith(URL + "/") and u[len(URL) + 1:].split("#")[0] in stranky:
                return f"{URL}/{koren_jazyka(jazyk)}{u[len(URL) + 1:]}"
            return u
        cesta, zbytek = re.match(r"([^?#]*)(.*)", u, re.S).groups()
        cil = posixpath.normpath(posixpath.join("/" + adresa, cesta)).lstrip("/")
        je_stranka = (cil + "/" if cil else "") in stranky
        nova = posixpath.relpath("/" + (koren_jazyka(jazyk) if je_stranka else "") + cil, "/" + koren_jazyka(jazyk) + adresa)
        return nova + ("/" if je_stranka else "") + zbytek

    def znacka(m):
        z = m[0]
        if 'rel="alternate"' in z:
            return z
        z = re.sub(r'( (?:href|src)=")([^"]*)(")', lambda n: n[1] + jeden(n[2]) + n[3], z)
        z = re.sub(r'( srcset=")([^"]*)(")', lambda n: n[1] + ", ".join(" ".join([jeden(k.split()[0])] + k.split()[1:]) for k in n[2].split(",")) + n[3], z)
        return re.sub(r'(property="og:url" content=")([^"]*)(")', lambda n: n[1] + jeden(n[2]) + n[3], z)
    return ZNACKA.sub(znacka, s).replace("licenses/by/4.0/deed.cs", f"licenses/by/4.0/{JAZYKY[jazyk]['deed']}")


# ----------------------------------------------------------------- texty ve skriptech

def texty_js(s):
    """Texty, které na stránku vypisuje web.js: T("…") a jména z obce.js, pokud je stránka načítá."""
    texty = JS_TEXT.findall((ROOT / "skripty/web_sablony/web.js").read_text(encoding="utf-8")) if "web.js?" in s else []
    if m := re.search(r'src="[^"]*?(\w+/obce\.js)', s):
        data = json.loads((WEB / m[1]).read_text(encoding="utf-8").removeprefix("const HLEDANI=").rstrip(";\n"))
        texty += [data["nenalezeno"], *data["barvy"], *data["uzemi"].values()]
    return list(dict.fromkeys(texty))


def preloz(s, jazyk, adresa, stranky, preklady):
    """Česká stránka na `adresa` (od kořene webu) -> (stránka v jazyce, nepřeložené úseky)."""
    p = Prekladac(jazyk, preklady)
    js = {t: p.text(t)[0] for t in texty_js(s)}
    s = re.sub(r'<p class="jazyky">.*?</p>\n', "<!--jazyky-->", s)
    s = odkazy(p.stranka(s), jazyk, adresa, stranky).replace("<!--jazyky-->", prepinac(adresa, jazyk))
    s = s.replace('<html lang="cs">', f'<html lang="{jazyk}">', 1)
    if js := {a: b for a, b in js.items() if a != b}:
        s = s.replace("<script", f"<script>const PREKLAD={json.dumps(js, ensure_ascii=False).replace('</', '<' + chr(92) + '/')}</script>\n<script", 1)
    return s, p.chybi


# ----------------------------------------------------------------- doplnění slovníků

def ceske_stranky():
    cizi = {j for j in JAZYKY if j != "cs"}
    return {(f.parent.relative_to(WEB).as_posix() + "/").removeprefix("./"): f.read_text(encoding="utf-8")
            for f in sorted(WEB.rglob("index.html")) if f.relative_to(WEB).parts[0] not in cizi}


def main():
    jazyk, kontrola = sys.argv[1], "--kontrola" in sys.argv
    slozka = SLOVNIKY / jazyk
    kde = {}      # úsek -> mapy, na kterých je
    for adresa, s in ceske_stranky().items():
        p = Prekladac(jazyk)
        p.stranka(re.sub(r'<p class="jazyky">.*?</p>\n', "", s))
        for t in texty_js(s):
            p.text(t)
        for t in p.useky:
            kde.setdefault(t, set()).add(adresa.split("/")[0])
    mam = slovnik(jazyk)
    spatne = {a: z for a in kde if a in mam and (z := chyby_prekladu(a, mam[a]))}
    for a, z in spatne.items():
        print(f"! {'; '.join(z)}\n    {a[:150]}\n    {mam[a][:150]}")
    print(f"{jazyk}: úseků {len(kde)}, nepřeložených {len(kde.keys() - mam.keys())}, zaniklých {len(mam.keys() - kde.keys())}, s chybou {len(spatne)}")
    if kontrola:
        return
    soubory = {}
    for t, mapy in kde.items():
        soubory.setdefault("spolecne" if len(mapy) > 1 or mapy == {""} else next(iter(mapy)), []).append((t, mam.get(t, "")))
    for f in slozka.glob("*.po"):
        if f.stem not in soubory:
            f.unlink()
    for jmeno, zaznamy in soubory.items():
        zapis_po(slozka / f"{jmeno}.po", jazyk, zaznamy)


if __name__ == "__main__":
    main()
