"""Obsah webové stránky mapy Polska (https://etnomapy.kosarky.cz/polsko/). Mapa je polsky, stránka česky.

Stránku z něj sestaví skripty/web.py, kostra a společné části jsou ve skripty/web_spolecne.py. Co modul musí obsahovat,
popisuje záhlaví mapy/slovacko/web_obsah.py.
"""
from pathlib import Path
import geopandas as gpd
import katalog
import web_spolecne as W
import web_sporna
from web_spolecne import cislo, e

MAPA = katalog.nacti(Path(__file__).resolve().parent.name)
SP = katalog.modul(MAPA.SKRIPTY / "sporne_prehled.py")
BAZHUM = "https://bazhum.muzhp.pl/media/texts/"
KAMOCKI = "https://books.akademicka.pl/publishing/catalog/book/349"
FISCHER = "https://polona.pl/preview/8c7e9466-6fd5-4a0c-9e3e-216877a41b20"
FONTIUM = "https://data.atlasfontium.pl/"
PRAVIDLA = f"{W.REPO}/blob/main/mapy/polsko/seznamy_obci/pravidla_zarazeni.csv"

KONCEPTY = [
    ("A", "koncept_A_prehledna", "Přehledná",
     f"{len(MAPA.REGIONY)} národopisných krajů na stínovaném reliéfu, s městy a řekami; tenkou čárkovanou čarou skupiny a malé kraje "
     "(Kašuby, Kurpie, Łowicko, Podhalí, Lemkové a další). Mapa je ve formátu A3 na šířku v měřítku 1 : 2 500 000. Texty jsou polsky.",
     "Celé Polsko na jednom listu, bez prázdných míst. Šrafa odlišuje kraje, jejichž původní obyvatelé ve 40. letech 20. století "
     "většinou odešli nebo byli vysídleni, a přechodná pásma mezi sousedy.",
     "Hranice velkých krajů jsou přibližné. Skupiny jsou vyznačené jen tam, kde prameny vyjmenovávají nebo vymezují jejich obce, některé "
     "známé proto chybějí."),
]

TITUL = "Polsko – etnografická mapa národopisných krajů a skupin | Etnomapy"
PODTITUL = "etnografická mapa Polska"
POPIS = (f"Mapa {len(MAPA.REGIONY)} národopisných krajů Polska kolem roku 1900 a jejich skupin – Kašuby, Kurpie, Łowicko, Podhalí, Lemkové "
         "a další – volně ke stažení a k tisku jako plakát. Přehled krajů, sporná území, prameny a postup.")
POPIS_KRATCE = f"Mapa {len(MAPA.REGIONY)} národopisných krajů Polska volně ke stažení a k tisku."
ROZCESTNIK = (f"{len(MAPA.REGIONY)} krajů od Pomoří po Karpaty a uvnitř nich skupiny jako Kašubové, Kurpie nebo Goralé z Podhalí. "
              "Texty na mapě jsou polsky.")
NAHLED = "koncept_A_prehledna"
OKRAJ = "1 : 2 500 000"
UVOD = f"""<p class="lead">Mapa národopisných krajů Polska kolem roku 1900 – od Kašub u Baltu přes Velkopolsko, Mazovsko a Malopolsko
po Goraly v Karpatech – volně ke stažení pro každého, kdo si ji chce vytisknout jako plakát nebo ji použít v dalších materiálech.
Texty na mapě jsou polsky.</p>
<p class="uvod">Polsko nemá jedno uznávané národopisné členění. Mapa má proto vlastní velké kraje podle historických správních hranic
a uvnitř nich skupiny a malé kraje, jejichž obce prameny vyjmenovávají nebo vymezují. Kdo chce Polsko rozdělit jinak, najde
v <a href="{W.REPO}">repozitáři projektu</a> data, skripty i návod (soubor <a href="{W.REPO}/blob/main/AGENTS.md">AGENTS.md</a>).</p>
<p class="pozn">Mapa je kreslená z otevřených dat GUGiK, OpenStreetMap, Atlas Fontium a Copernicus. Smíte ji šířit a upravovat,
i komerčně, pod licencí CC BY 4.0 (uveďte zdroj); podrobně v oddílu <a href="#licence">Licence a podkladová data</a>.</p>"""

OSIDLENO = "Původní obyvatelé v roce 1945 a po něm většinou odešli nebo byli vysídleni a kraj osídlili lidé z jiných částí Polska a z území připojených k Sovětskému svazu."
POPIS_REGIONU = {
    "Pomorze": "Od Kašub u Baltu přes Kociewie po Bory Tucholské, na západě s Bytowskem, na pravém břehu Visly s Powiślem.",
    "Ziemia chełmińska i dobrzyńska": "Pravý břeh Visly mezi Grudziądzem, Toruní a Rypinem: chełmińská, lubawská a dobrzyńská země.",
    "Kujawy": "Mezi Bydhoští, Inowrocławí a Włocławkem, na levém břehu Visly a kolem jezera Gopło.",
    "Wielkopolska": "Povodí střední Warty od Międzychodu po Konin, na severu s Krajnou a Pałukami, na jihu po Rawicz a Kališ.",
    "Sieradzkie i Łęczyckie": "Střed země kolem Sieradze, Łęczyce, Piotrkowa a Lodže, na jihu po Wieluń.",
    "Mazowsze": "Kraj kolem Varšavy a střední Visly, na severu po Kurpie a okolí Łomży, na jihozápadě s Łowickem a Rawskem.",
    "Podlasie i Suwalszczyzna": "Východ země od Suwałk přes Białystok po Białou Podlaskou; na východním okraji pásmo, kde vedle sebe "
                                "žili Poláci a východní Slované.",
    "Lubelszczyzna": "Kraj kolem Lublinu, na severu po Siedlce, na jihu po Zamość a Janów Lubelski.",
    "Chełmszczyzna": "Pás podél Bugu od Włodawy přes Chełm a Hrubieszów po Tomaszów Lubelski, na jihozápadě po Biłgoraj. Do let 1944–1947 tu "
                     "vedle sebe žili Poláci a východní Slované.",
    "Małopolska": "Od Krakova a Tarnowa přes Kielce po Radom a Sandoměř, na západě s Čenstochovou a Dąbrowskou pánví.",
    "Góralszczyzna": "Karpaty od Żywce po Poprad: Podhalí pod Tatrami, polská část Oravy a Spiše, Babí hora, Gorce a Pieniny.",
    "Ziemia przemyska i sanocka": "Povodí Sanu od Sanoku přes Přemyšl po Leżajsk, na východě s Lubaczówem, na západě s Řešovem a větší částí Rzeszowiaků.",
    "Górny Śląsk i Opolszczyzna": "Kraj podél horní Odry kolem Opolí, Ratiboře a hornoslezských průmyslových měst; u Ratiboře a Hlubčic "
                                  "i vesnice Moravců.",
    "Śląsk Cieszyński": "Polská část Těšínska mezi Olzou a Białou, na jihu se slezskými Goraly.",
    "Łemkowie, Bojkowie, Rusini": "Nízké Beskydy a Bieszczady, čtyři vesnice u Szczawnice a ostrůvek u Krosna. Mapa ukazuje stav do vysídlení "
                                  "v letech 1944–1947.",
    "Warmia": "Okolí Olsztyna, kde před válkou žili vedle Němců i polsky mluvící Varmijci. Velká část obyvatel po roce 1945 odešla nebo byla vysídlena.",
    "Mazury": "Jezerní kraj od Ostródy po Ełk, do roku 1945 jih Východního Pruska. Velká část domácích Mazurů po válce odešla nebo byla vysídlena.",
    "Dolny Śląsk": f"Kraj kolem Vratislavi od Krkonoš a Kladska po Hlohov. {OSIDLENO}",
    "Ziemia Lubuska": f"Západ země kolem Zielone Góry a Gorzowa; u Babimostu několik domácích polských vesnic. {OSIDLENO}",
    "Pomorze Zachodnie": f"Kraj od Štětína po Słupsk a Piłu. {OSIDLENO}",
    "Żuławy i Gdańsk": f"Nížina mezi Gdaňskem, Malborkem a Elblągem. {OSIDLENO}",
    "Dawne Prusy Wschodnie": f"Okolí Bartoszyc, Lidzbarku Warmińského a Kętrzyna, odděleně okolí Iławy. {OSIDLENO}",
}

DELENI = [
    ("J. Karłowicz: Lud (1904)",
     "Popisuje lid podle historických zemí a podle území připadlých Rusku, Prusku a Rakousku a vypisuje místní jména skupin. Sieradzko a okolí Kališe uvádí v oddílu "
     "o Malopolsku."),
    ("A. Fischer: Lud polski (1926)",
     "Osm skupin hlavně podle nářečí: Velkopolané, Łęczycané, Sieradzané, Kujavané, Pomořané, Slezané, Malopolané a Mazuři (obyvatelé Mazovska). Kociewie, Bory "
     "Tucholské, chełmińskou a dobrzyńskou zemi i Varmii řadí ke Kujavám. Popisuje hlavně "
     "meziválečné Polsko, zmiňuje ale i skupiny za tehdejší hranicí, například Slovince."),
    ("Atlas polských lidových krojů (od roku 1949)",
     "Sešity po jednotlivých krojích v pěti oblastech: Pomoří, Velkopolsko, Slezsko, Mazovsko se Sieradzkem a Malopolsko. Hranice "
     "po obcích neuvádí a na jeho přehledové mapě zůstávají velká bílá místa."),
    ("Polský etnografický atlas (podle Z. Kłodnického 2021)",
     "Podle rozšíření jednotlivých jevů vychází severovýchodní a západní provincie, v nich čtyři oblasti a dvě pomezí, karpatské "
     "a severovýchodní."),
    ("J. Kamocki: Zasięgi polskich grup etnograficznych (2021)",
     "Šest základních skupin a skoro sto menších, rozlišených podle kroje, nářečí, zvyků a hlavně podle toho, za koho se lidé sami mají. "
     "Mapa ukazuje stav roku 2020 včetně skupin poválečných osadníků."),
]

PRAMENY = [
    ("J. Kamocki: [Zasięgi polskich grup etnograficznych] (Księgarnia Akademicka, Kraków 2021)", KAMOCKI),
    ("A. Fischer: [Lud polski] (Lwów – Warszawa – Kraków 1926), s. 12–19", FISCHER),
    ("J. Karłowicz: [Lud. Rys ludoznawstwa polskiego] (Lwów 1904)", "https://polona.pl/preview/072553a4-7754-4456-a3fe-c11587455274"),
    ("A. W. Brzezińska, M. Tymochowicz: [Atlas Polskich Strojów Ludowych 1949–2019] (Nauka 1/2019)",
     "https://nauka-pan.pl/index.php/nauka/article/download/799/833/823"),
    ("Z. Kłodnicki: [Etnograficzne atlasy Polski] (Łódzkie Studia Etnograficzne 60, 2021)", "https://apcz.umk.pl/LSE/article/view/35986"),
    ("O. Kolberg: Lud a Mazowsze, zvlášť svazky W. Ks. Poznańskie (1876, 1877), Mazowsze (1887, 1888), Lubelskie (1883) a Chełmskie (1890)", ""),
    ("W. Pol: [Rzut oka na północne stoki Karpat] (Kraków 1851) – Podhalí, Goralé a sousední skupiny",
     "https://archive.org/details/rcin.org.pl.WA51_6854_PAN13984_r1854_Rzut-na-stoki_3796"),
    ("Małopolskie Centrum Kultury Sokół: [Etnozagroda] – karpatské skupiny", "https://www.etnozagroda.pl/"),
    ("M. Rak a další: [Kliszczacy – gwara i kultura] (Kraków 2022)", "https://doi.org/10.12797/9788381387187"),
    ("Ł. P. Zapała: [Kosa w gwarze i kulturze Zagórzan] (Gwary Dziś 9, 2017)", "https://doi.org/10.14746/gd.2017.9.11"),
    ("S. Flizak: [Strój Zagórzan] (Atlas Polskich Strojów Ludowych, 1956)", "https://cyfrowaetnografia.pl/s/cyfrowa-etnografia/item/37220"),
    ("R. Reinfuss: [Pogranicze krakowsko-góralskie] (Lud 36, 1946) – severní hranice Goralů", "https://cyfrowaetnografia.pl/s/cyfrowa-etnografia/item/32990"),
    ("R. Reinfuss: [Próba charakterystyki etnograficznej Rusi Szlachtowskiej] (Lud 37, 1947)", "https://cyfrowaetnografia.pl/s/cyfrowa-etnografia/item/30703"),
    ("R. Reinfuss: [Strój Górali szczawnickich] (Atlas Polskich Strojów Ludowych, 1949)", "https://cyfrowaetnografia.pl/s/cyfrowa-etnografia/item/35793"),
    ("E. Starek: [Strój spiski] (Atlas Polskich Strojów Ludowych, 1954)", "https://cyfrowaetnografia.pl/s/cyfrowa-etnografia/item/4181"),
    ("E. Starek: [Strój orawski] (Atlas Polskich Strojów Ludowych, 1966)", "https://cyfrowaetnografia.pl/s/cyfrowa-etnografia/item/35275"),
    ("F. Kotula: [Strój rzeszowski] (Atlas Polskich Strojów Ludowych, 1951)", "https://cyfrowaetnografia.pl/s/cyfrowa-etnografia/item/4149"),
    ("F. Kotula: [Strój łańcucki] (Atlas Polskich Strojów Ludowych, 1955)", "https://cyfrowaetnografia.pl/s/cyfrowa-etnografia/item/4176"),
    ("Powiat Limanowa: [Etnografia Ziemi Limanowskiej] – Lachové od Dobré", "https://powiat.limanowski.pl/etnografia/"),
    ("I. Kulak: [Spiskie pogranicza i kontakty językowe] (Gwary Dziś 18, 2025)", "https://doi.org/10.14746/gd.2025.18.6"),
    ("M. Barwiński: [Współczesna tożsamość etniczna i kulturowa Łemków na obszarze Łemkowszczyzny – uwarunkowania i konsekwencje] (Folia Geographica Socio-Oeconomica 2, 1999)",
     f"{BAZHUM}acta-universitatis-lodziensis-folia-geographica-socio-oeconomica/1999-numer-2/"
     "acta_universitatis_lodziensis_folia_geographica_socio_oeconomica-r1999-t-n2-s53-69.pdf"),
    ("A. Wilk: [Zmiany w rozmieszczeniu i strukturze ludności łemkowskiej na terenie powiatu nowosądeckiego] (Studia Geohistorica 8, 2020)",
     "https://apcz.umk.pl/AZMDDP/article/download/SG.2020.04/27137/72914"),
    ("J. Wolski (red.): [Bojkowszczyzna Zachodnia – wczoraj, dziś i jutro] (IGiPZ PAN, Warszawa 2016) – soupis sídel",
     "https://www.igipz.pan.pl/tl_files/igipz/ZGiK/osoby/wolski/publikacje/wolski_rozdzial_1.pdf"),
    ("S. Dubiel-Dmytryszyn (red.): [Ruś Krośnieńska] (Węglówka 2013) – Rusíni od Krosna", "https://www.lemko.org/pdf/Dubiel_RK2013.pdf"),
    ("M. Kowalski: [Morawianie (Morawcy) w Polsce] (Studia z Geografii Politycznej i Historycznej 5, 2016)",
     "https://czasopisma.uni.lodz.pl/studiageogr/article/download/1235/907/6529"),
    ("M. Walancik: [Symbole w społeczności regionu Zagłębia Dąbrowskiego] (Studia Edukacyjne 49, 2018)",
     "https://pressto.amu.edu.pl/index.php/se/article/download/25943/23695"),
    ("Nadmorski (J. Łęgowski): [Kaszuby i Kociewie] (1892)", "https://archive.org/details/rcin.org.pl.WA248_191134_F-18-675_legowski-kaszuby_o_159436"),
    ("A. Łosiński: [Gochy i Zabory w badaniach kaszuboznawczych] (Acta Cassubiana 10, 2008) – Bytowsko a Zabory",
     f"{BAZHUM}acta-cassubiana/2008-tom-10/acta_cassubiana-r2008-t10-s110-129.pdf"),
    ("A. Hilferding, cesta 1856, německy v knize F. Tetznera [Die Slowinzen und Lebakaschuben] (Berlin 1899)",
     "https://archive.org/details/dieslowinzenund00tetzgoog"),
    ("B. Ocieczek, Z. Gierczyk: [Kociewie na turystycznym szlaku] (Studia Periegetica 5)",
     "https://journals.wsb.poznan.pl/index.php/sp/article/download/245/264/288"),
    ("T. Karasiewicz, B. Szyda: [Znaczenie kultury ludowej] pro Bory Tucholské (2017)",
     "https://cepl.sggw.edu.pl/wp-content/uploads/sites/75/2021/08/Karasiewicz_Szyda.pdf"),
    ("H. Chałupczak: [Polsko-Katolickie Towarzystwo Szkolne na Powiślu] (Komunikaty Mazursko-Warmińskie 4/1995)",
     f"{BAZHUM}komunikaty-mazursko-warminskie/1995-numer-4/komunikaty_mazursko_warminskie-r1995-t-n4-s367-383.pdf"),
    ("K. Dziczek, B. Kołsut: [Dziedzictwo kulturowe regionu Pałuk] (Rozwój Regionalny i Polityka Regionalna 74, 2025)",
     "https://pressto.amu.edu.pl/index.php/rrpr/article/download/48512/39321/117971"),
    ("H. Karaś (red.): [Dialekty i gwary polskie] (Uniwersytet Warszawski) – Krajna a přehled nářečí", "https://gwarypolskie.uw.edu.pl/"),
    ("K. Dziubata o Biskupizně, [Lud 102] (2018), s. 560", "https://apcz.umk.pl/LUD/article/download/18701/16200/45085"),
    ("M. Hamielec, A. Miara: [Hazy] (Muzeum Ziemi Rawickiej, Rawicz 2022) – Chazáci", "https://cpanel.muzeum.rawicz.pl/images/hazy.pdf"),
    ("Z. Majerowicz: [Tradycje kulturowe Chazów/Hazów] (Etnografia Polska 69, 2025)", "https://doi.org/10.23858/EP69.2025.4105"),
    ("A. Słabig: [Problem polskiej ludności rodzimej na ziemi lubuskiej w latach 1945–1960] (Klio 68, 2023) – Babimojsko",
     "https://apcz.umk.pl/KLIO/article/download/42901/38002/134163"),
    ("W. Rakowski: [Proces zmian ludnościowych na terenie Kurpi 1950–1988] (Zeszyty Naukowe OTN 12, 1998)",
     f"{BAZHUM}zeszyty-naukowe-ostroeckiego-towarzystwa-naukowego/1998-tom-12/zeszyty_naukowe_ostroleckiego_towarzystwa_naukowego-r1998-t12-s131-150.pdf"),
    ("K. Braun: [Oblicze etnograficzne współczesnego województwa mazowieckiego] (Rocznik Mazowiecki 11, 1999) – Kurpie Białe",
     f"{BAZHUM}rocznik-mazowiecki/1999-tom-11/rocznik_mazowiecki-r1999-t11-s39-55.pdf"),
    ("A. Błachowski: [Konkurs na twórczość ludową południowego Mazowsza] (Rocznik Muzeum Mazowieckiego w Płocku 5, 1973) – Kołbielsko",
     f"{BAZHUM}rocznik-muzeum-mazowieckiego-w-pocku/1973-tom-5/rocznik_muzeum_mazowieckiego_w_plocku-r1973-t5-s16-36.pdf"),
    ("[Stroje ludowe], hesla o łowickém, opočinském a dąbrowieckém kroji", "https://strojeludowe.net/"),
    ("Powiat Tomaszów Mazowiecki: [Kultura ludowa] – Rawsko a Opočinsko", "https://powiat-tomaszowski.pl/kultura-ludowa.html"),
    ("[Skorowidz miejscowości Rzeczypospolitej Polskiej, díl 5: Województwo białostockie] – sčítání 1921, východ Podlasí",
     "https://polona.pl/preview/64ead9c3-84f4-4022-bf55-6ce557877cd6"),
    ("K. D. Kadłubiec: [O kształtowaniu kulturowego oblicza cieszyńskiej ziemi] (Górnośląskie Studia Socjologiczne 12, 2021)",
     "https://doi.org/10.31261/GSS_SN.2021.12.02"),
    ("H. Rusek: [„Inny” Śląsk – południowe rubieże województwa śląskiego] (Górnośląskie Studia Socjologiczne 5, 2014)",
     "https://journals.us.edu.pl/index.php/GSS_SN/article/download/20174/15694/105534"),
    ("Z. Gloger: [Geografia historyczna ziem dawnej Polski] (Kraków 1900)",
     "https://literat.ug.edu.pl/glogre/0005.htm"),
    ("O. Kolberg: [Lud XV] (1882) – rozsah Pałuk",
     "https://archive.org/details/lud02kolbgoog"),
    ("K. Mátyás: [Rabsice dawnej puszczy sandomierskiej] (Lwów 1905) – lasowské vsi",
     "https://pl.wikisource.org/wiki/Rabsice_dawnej_puszczy_sandomierskiej"),
    ("K. Kowalik: [Z dorobku polskiej dialektologii przełomu XX i XXI wieku w zakresie badania gwary lasowskiej] (Studia Linguistica 13, 2018)",
     "https://studialinguistica.uken.krakow.pl/article/download/5213/4885/17255"),
    ("L. Bednarczuk: [Językowe pogranicza polszczyzny] (Gwary Dziś 9, 2017) – Dolinané a Suwalsko",
     "https://doi.org/10.14746/gd.2017.9.7"),
    ("M. Kowalik: [Haft krzczonowski] (Zeszyty Wiejskie 30, 2024)",
     "https://doi.org/10.18778/1506-6541.30.03"),
    ("J. Adamczewski: [Budownictwo ludowe na Pałukach] (Studia Lednickie 7, 2002)",
     "https://bazhum.muzhp.pl/media/texts/studia-lednickie/2002-tom-7/studia_lednickie-r2002-t7-s193-238.pdf"),
    ("Další doklady k jednotlivým sporným územím: [přehled v repozitáři projektu]", f"{W.REPO}/blob/main/mapy/polsko/sporne_body/PREHLED.md"),
]
LIC_REGIONY = f"""<li><strong>Vymezení krajů a zařazení obcí:</strong> vlastní členění; velké kraje podle historických správních hranic,
skupiny a malé kraje podle pramenů uvedených u každého řádku <a href="{PRAVIDLA}">tabulky zařazení</a>.</li>"""

SPORNE_UVOD = f"""<p>Prameny se v Polsku shodují na jádrech velkých krajů, méně už na jejich okrajích a na rozsahu menších skupin. Jednou vycházejí
z kroje, jindy z nářečí, ze správy, z vyznání nebo z toho, za koho se lidé sami měli. Tady je {len(SP.BODY)} území, na jejichž zařazení nebo rozsahu
se neshodnou, a u každého jednotlivé názory: kdo je zastává a o co se opírají.</p>
<p>Pořadí názorů nevyjadřuje jejich váhu. Kam mapa obec řadí, ukazuje u každého území detail a sloupec „v mapě“. O správnosti ostatních
názorů to nic neříká. Obcí se tu rozumí gmina, u gmin rozdělených mezi víc krajů nebo skupin jednotlivá vesnice.</p>"""


def pripravit():
    web_sporna.pripravit(MAPA, SP.BODY)


def podstranky():
    """Podstránka /polsko/sporna/: všechna sporná území podrobně."""
    return web_sporna.podstranky(SP.SU, SPORNE_UVOD)


def oddily():
    kraje, stat = W.legenda_regionu(MAPA, MAPA.LEGENDA, MAPA.BARVY, {r: (f"<strong>{e(MAPA.CESKY[r][0].upper() + MAPA.CESKY[r][1:])}.</strong> " if MAPA.CESKY[r] != r else "") + e(t)
                                                                      for r, t in POPIS_REGIONU.items()},
                                    uzsi="Skupiny a malé kraje", katastry=False, jazyk="pl")
    plocha, obce = (sum(s[k] for s in stat.values()) for k in ("plocha", "obce"))
    ku = gpd.read_file(MAPA.PODKLAD, layer="ku", ignore_geometry=True)
    skupin = len({p.removesuffix(" (do 1945)") for p in ku["podoblast"].dropna() if p})
    return [
        ("mapy", "Mapa", "Mapa ke stažení", """<p class="pozn">Vektorové PDF je připravené pro tisk na A3. Pro větší plakát můžete zvolit formát A1 až B0.
Pouze stínování terénu je vložené jako rastrový obrázek. Kliknutím na náhled mapu zvětšíte.</p>"""),

        ("regiony", "Kraje", "Kraje na mapě", f"""{W.cisla([(len(stat), "krajů"),
          (skupin, "skupin a malých krajů"),
          (f"{cislo(plocha)} km²", "celé Polsko"),
          (cislo(obce), "obcí (gmin)")])}
{kraje}
<p class="pozn">Počty platí pro hranice na mapě. Obec znamená gminu, která mívá víc vesnic; gmina rozdělená mezi víc krajů se počítá k tomu,
ve kterém má největší část.</p>"""),

        ("deleni", "Různá dělení", "Jak Polsko dělí prameny", f"""<p>Celostátní práce se shodují na jádrech Velkopolska, Malopolska, Mazovska, Slezska
a Pomoří. Nejvíc se liší v zařazení středu země a dolní Visly. Hranice po obcích neuvádí pro celé Polsko žádná z nich. Pořadí
nevyjadřuje jejich váhu.</p>
{W.tabulka(["Pramen", "Dělení"], [(f"<strong>{e(p)}</strong>", e(t)) for p, t in DELENI])}
<p class="pozn">Víte o některé obci víc – kam se podle kroje, nářečí nebo zvyků hlásí?
Napište mi na <a href="mailto:{W.KONTAKT}">{W.KONTAKT}</a>.</p>"""),

        web_sporna.oddil(SP.SU, SPORNE_UVOD, f"Všech {len(SP.BODY)} území podrobně: názory, doklady a detailní mapy"),

        ("postup", "Jak mapa vznikla", "Jak mapa vznikla", f"""<ul class="fakta">
<li>Kraje se skládají z <strong>gmin</strong>. Tam, kde prameny vyjmenovávají jednotlivé vesnice nebo hranice gminou prochází, je gmina
rozdělená na vesnice (obręby, obdoba českých katastrů).</li>
<li><strong>Velké kraje</strong> nepřebírají členění jednoho autora. Vedou po dnešních gminách podle historických hranic:
vojvodství 16. století, správních celků z doby kolem roku 1900 a předválečné státní hranice. S krojem ani nářečím se tyto hranice nemusí krýt,
proto jsou jen přibližné.</li>
<li><strong>Skupiny a malé kraje</strong> (tenká čárkovaná čára) jsou vyznačené jen tam, kde prameny vyjmenovávají nebo vymezují obce. Pramen je u každého
řádku <a href="{PRAVIDLA}">tabulky zařazení</a>. Vesnici, která leží mezi vyjmenovanými a výčet ji neuvádí, řadí mapa k okolní
skupině a v tabulce je to napsané.</li>
<li>Lasowiaci, Pogórzané, Dolinané ani oblast krzczonowského kroje a krojů Horního Slezska <strong>vyznačené nejsou</strong>,
protože k nim chybí použitelný výčet obcí.</li>
<li>Rzeszowiaci jsou podle krojových sešitů F. Kotuly (1951 a 1955), u Przeworska jen podle jeho slovního vymezení. Leží po obou stranách hranice
dvou velkých krajů. Severní okraj Goralů a přechodný pás před ním vychází z R. Reinfusse (1946).</li>
<li><strong>Šedá šrafa</strong> označuje stav před rokem 1945, v Karpatech do roku 1947. Tamní obyvatelé pak většinou odešli nebo byli vysídleni.
Horní Slezsko a Opolsko šrafu kromě Hlubčicka nemají, protože tam velká část domácích zůstala.</li>
<li><strong>Bílá šrafa</strong> označuje přechodná pásma a obce, které prameny řadí ke dvěma sousedům.</li>
<li>Vymezení Moravců se řídí tím, za koho se lidé měli, ne nářečím, a stojí hlavně na jedné práci (M. Kowalski 2016). Že se Slovinci sami tak nazývali,
dokládá hlavně A. Hilferding (1856).</li>
<li>Mapa J. Kamockého a M. Skawińského (2021) sloužila jen k porovnání. Z textu Kamockého knihy pochází vymezení slezských Goralů a Rawska
a čára, na východ od níž je na Podlasí vyznačené smíšené pásmo.</li>
</ul>"""),

        ("prameny", "Prameny", "Prameny", W.prameny(PRAMENY)),

        ("licence", "Licence", "Licence a podkladová data",
         W.licence([LIC_REGIONY, W.LIC_GUGIK, W.LIC_FONTIUM, W.LIC_RELIEF, W.lic_osm_okoli(MAPA), W.LIC_IKONA],
                   W.citace(MAPA, [("", "podkladová data GUGiK 2026, Atlas Fontium (IH PAN), OpenStreetMap, Copernicus")]))),

        ("kontakt", "Kontakt", "Kontakt", f"""<p>Podněty, opravy a dotazy posílejte na <a href="mailto:{W.KONTAKT}">{W.KONTAKT}</a>.
Zvlášť mě zajímají soupisy obcí národopisných skupin a doklady k okrajům krajů.</p>
{W.tisk()}"""),
    ]
