#!/usr/bin/env python3
"""Sporná území Polska: texty (názory pramenů a doklady), detailní mapy a sporne_body/PREHLED.md.

Formát seznamu BODY a pravidla pro texty popisuje skripty/sporna_uzemi.py. Jednotkou je gmina, u dělených gmin ves; sloupec OKRES je powiat.

Spuštění z kořene projektu:  .venv/bin/python -I mapy/polsko/skripty/sporne_prehled.py [kód území ...]
Bez kódu nakreslí detaily všech území do sporne_body/mapy/; přehled se zapíše vždy.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3] / "skripty"))
import katalog
import sporna_uzemi

MAPA = katalog.mapa_skriptu(__file__)
KAM = "J. Kamocki (2021"
FIS = "A. Fischer (1926"
POL = "W. Pol (1851"
NITSCH = "K. Nitsch (1911"
KASPRZYK = "Průzkum souborů, D. Kasprzyk a A. Kurpiel (2015"
STROJE = "Přehled krojů strojeludowe.net"
REIN = "R. Reinfuss (1946"
GWARY = "Přehled nářečí gwarypolskie.uw.edu.pl"
ETNO = "Portál Etnozagroda"
KAM_MAPA = "**Mapa J. Kamockého a M. Skawińského (2021)**"
SCITANI = "Sčítání 1921 (Skorowidz miejscowości, díl"

BODY = [
    # --- střed
    dict(
        kod="01_sieradzko_leczycko", cislo="1", nazev="Sieradzko a Łęczycko",
        uvod="Dvě stará vojvodství leží mezi Velkopolskem, Malopolskem a Mazovskem. Prameny se liší v tom, zda tvoří vlastní celek a ke které velké oblasti "
             "patří. Výsledek záleží na tom, jestli autor posuzuje nářečí, kroj, nebo starou správu.",
        nazory=[("", [
            ("Samostatné kraje",
             [f"{FIS}, s. 12–14) má Sieradzany a Łęczycany jako dvě samostatné skupiny.",
              f"{KAM}, s. 96) mluví o vlastním celku a připomíná, že ho jedni pokládají za část Mazovska a jiní Velkopolska.",
              "J. Gajek (podle přehledu nářečí gwarypolskie.uw.edu.pl, s. 714) popisuje sieradzký region na styku Malopolska, Slezska a Velkopolska."]),
            ("K Mazovsku",
             ["Atlas polských lidových krojů má podle Kamockého (s. 96) jednu oblast „Mazowsze i Sieradzkie“.",
              "O. Kolberg (sv. 22, 1889, s. 12–13) píše, že se kroj Łęczycka téměř shoduje s krojem u Łowicze."]),
            ("K Velkopolsku",
             ["A. Zakrzewski (podle časopisu Wisła 1902, s. 111–112) řadí Kališany, Kujavany i Łęczycany do velkopolské skupiny.",
              "O. Kolberg (sv. 23, 1890, s. 36 a 42) píše, že domy na Sieradzku připomínají poznaňské a mazuření (výslovnost s, c, z místo š, č, ž) je tu vzácné.",
              "K. Dejna a M. Kamińska (podle přehledu nářečí) počítají sieradzké i łęczycké nářečí k velkopolským."]),
            ("K Malopolsku",
             ["K. Nitsch a S. Urbańczyk (podle přehledu nářečí) řadí nářečí Sieradzka a Łęczycka k malopolským."]),
            ("Přechod",
             [f"{GWARY} označuje nářečí Łęczycka za přechodné mezi třemi velkými polskými nářečími."])])],
        mapy=["**Tato mapa** má Sieradzko a Łęczycko jako jeden kraj, vymezený hranicemi obou vojvodství v 16. století."],
        vyrez=(["Sieradz", "Łęczyca", ("Kłodawa", "kolski"), "Łódź", "Kutno", "Szczerców", "Błaszki", ("Brzeziny", "brzeziński")], 8),
        ku=[(["Sieradz", "Szadek"], "„vlastní“ Sieradzko podle přehledu nářečí"),
            (["Łęczyca", "Piątek"], "střed Łęczycka; kroj blízký Łowiczi (Kolberg 1889)"),
            (["Błaszki", "Warta"], "Kolberg (1890) je popisuje v oddílu Kaliskie"),
            (["Kutno", "Krośniewice"], "okraj Łęczycka, Mazovska a Kujav"),
            (["Łódź"], "město v łęczyckém vojvodství")]),
    dict(
        kod="02_piotrkow_opocno_wielun", cislo="2", nazev="Piotrkowsko, Opočinsko, Wieluńsko a Radomszczańsko",
        uvod="Jih a východ dnešního Lodžského vojvodství popisují prameny jako části Sieradzka a Łęczycka, jako Malopolsko, nebo jako přechod. Opočinsko má "
             "výrazný kroj a leží na staré hranici sandoměřské země.",
        nazory=[
            ("Piotrkowsko", [
                ("Součást sieradzko-łęczyckého celku",
                 [f"{KAM}, s. 98) ho uvádí jako málo odlišený region tohoto celku.",
                  "O. Kolberg (sv. 23, 1890, s. 38) popisuje jeho kroj společně se sieradzkým."]),
                ("Okraj Velkopolska", ["J. P. Dekowski (1954, podle Kamockého, s. 96) mluví o východním okraji Velkopolska."]),
                ("K Malopolsku", [f"{FIS}, s. 16) počítá k Malopolanům Piotrkowsko a části Kališska a kraje u Radomi."])]),
            ("Wieluńsko a Radomszczańsko", [
                ("Malopolské podle nářečí",
                 ["K. Nitsch (1960, podle přehledu nářečí) řadí okolí Radomska a Wieluně k západnímu Malopolsku.",
                  "H. Skoczylas-Stawska (2001, s. 22) má východní Wieluńsko za malopolské a jihozápad za ovlivněný Slezskem."]),
                ("Přechod k Sieradzku a Łęczycku", [f"{KAM}, s. 27) popisuje wieluńsko-radomszczańskou podskupinu jako přechodnou."])]),
            ("Opočinsko", [
                ("Severní Malopolsko",
                 ["I. Jaros (2001, s. 3 a 6) popisuje nářečí mezi Pilicí a Czarnou jako severomalopolské. Její širší zkoumané území podle ní nikdy netvořilo jeden celek.",
                  "O. Kolberg (sv. 20, 1887, s. 48–49) píše o sandoměřské mluvě, která se trochu blíží velkopolské."]),
                ("Region sieradzko-łęczyckého celku", [f"{KAM}, s. 97) ho řadí k sieradzkým regionům a pokládá ho mezi nimi za nejvýraznější."])])],
        mapy=["**Tato mapa** má Piotrkowsko, Wieluńsko a Radomszczańsko v kraji Sieradzkie i Łęczyckie, Opočinsko jako vymezenou skupinu v Malopolsku."],
        vyrez=(["Piotrków Trybunalski", "Opoczno", "Wieluń", "Radomsko", "Praszka", "Drzewica", "Kłobuck"], 8),
        ku=[(["Piotrków Trybunalski", "Wolbórz", "Sulejów"], "Piotrkowsko"),
            (["Radomsko", "Pajęczno"], "Radomszczańsko; nářečí malopolské (Nitsch)"),
            (["Wieluń", "Pątnów"], "Wieluńsko; kroj se slezskými vlivy (J. Grajnert 1880 u Pątnowa)"),
            (["Opoczno", "Drzewica", "Żarnów"], "Opočinsko"),
            (["Klwów", "Przysucha"], "východní okraj Opočinska")]),
    dict(
        kod="03_rawsko_radomsko_kozienice", cislo="3", nazev="Rawsko, levý břeh Pilice, okolí Radomi a Kozienic",
        uvod="Řeka Pilica odděluje Rawsko od Opočinska, podobný kroj se ale nosil na obou březích. Dál na východě jde o hranici Malopolska a Mazovska u Radomi "
             "a o to, zda je okolí bývalého kozienického pralesa vlastním krajem.",
        nazory=[
            ("Levý břeh Pilice", [
                ("K Rawsku",
                 [f"{KASPRZYK}, s. 265): soubor z vesnice Królowa Wola se k Opočinsku nehlásí a mluví o Rawsku.",
                  "Stránka powiatu Tomaszów Mazowiecki řadí Rzeczycu a Królowu Wolu k Rawsku; za přirozenou hranici pokládá Pilici.",
                  "J. P. Dekowski (podle I. Jaros 2001, s. 3) končí Opočinsko na západě a severu na Pilici."]),
                ("K Opočinsku podle kroje",
                 [f"{STROJE} uvádí opočinský kroj i na levém břehu až po Rawu Mazowieckou, se středisky Rzeczyca a Sierzchowy.",
                  "O. Kolberg (sv. 20, 1887, s. 54) popisuje společný kroj Inowłódze a okolí Opoczna."]),
                ("Přechodné území", ["W. Paprocka (1970, s. 320) ho popisuje jako přechodné, které ale tvořilo určitý celek."])]),
            ("Rawsko", [("Samostatná mazovská skupina", [f"{KAM}, s. 103) má Mazury rawské jako jednu ze tří menších skupin na jihu Mazovska."])]),
            ("Okolí Radomi a Kozienic", [
                ("Hranice Malopolska a Mazovska v nářečí",
                 [f"{NITSCH}, s. 59) vede hranici mazovské výslovnosti mezi městy Radom a Kielce; Radom je na mazovské straně.",
                  "Týž autor (1960, podle přehledu nářečí) vymezuje severně od čáry Zwoleń – Opoczno pomezní pás.",
                  "Pásmo styku obou nářečí sahá podle A. Kowalské (podle přehledu nářečí) k čáře Opoczno – Radom, místy až ke Kielcům."]),
                ("Malopolsko s vlivem Mazovska", [f"{KAM}, s. 27) tak popisuje kroj a kulturu v bývalém radomském pralese.",
                "K. Braun (1999, s. 45) píše, že země mezi Radomkou a Kamiennou k Mazovsku nepatřila."]),
                ("Kozienice jako zvláštní okolí",
                 ["O. Kolberg (sv. 20, 1887, s. 57) popisuje kroj okolí Kozienic zvlášť, v oddílu Radomskie.",
                  "Průvodce D. Delekty a K. Zające (2010, s. 48) jmenuje osm vesnic, kde se zkoumal slavnostní ženský kroj okolí Kozienic."])])],
        mapy=["**Tato mapa** má Rawsko jako skupinu Mazovska. Gminy Rzeczyca, Cielądz, Lubochnia a sever gminy Inowłódz jsou v ní vyznačené šrafou jako přechod k Opočinsku."],
        vyrez=(["#Rawskie", "Opoczno", "Radom", "Kozienice", "Zwoleń"], 6),
        ku=[(["Rzeczyca"], "Rawsko podle powiatu, Opočinsko podle kroje"),
            (["k:Królowa Wola"], "soubor se hlásí k Rawsku (2015)"),
            (["k:Inowłódz"], "společný kroj s okolím Opoczna (Kolberg 1887)"),
            (["Cielądz", "Lubochnia"], "levý břeh Pilice v dosahu opočinského kroje"),
            (["Radom"], "na mazovské straně hranice výslovnosti (Nitsch 1911)"),
            (["Kozienice"], "zvláštní kroj okolí (Kolberg 1887)")]),
    dict(
        kod="04_kujawy", cislo="4", nazev="Kujavy a jejich okraje",
        uvod="Část národopisců má Kujavy za větev Velkopolska, část za samostatnou skupinu. Prameny se liší také v průběhu jižní hranice, v zařazení lesních Kujav "
             "a v tom, kam patří okolí Mogilna.",
        nazory=[
            ("Kujavy jako celek", [
                ("Samostatná skupina", [f"{FIS}, s. 14) je uvádí mezi hlavními skupinami."]),
                ("Větev Velkopolanů",
                 [f"{KAM}, s. 89 a 93) zmiňuje obojí pojetí a sám píše o třetí velké velkopolské skupině; dosah kroje, nářečí a tance se podle něj dost kryje.",
                  f"{NITSCH}, s. 85–86) nevidí v kultuře rozdíl proti Velkopolsku, v jazyce ano."])]),
            ("Jižní hranice", [
                ("Po čáru Gostynin – Krośniewice – Kłodawa – Konin", [f"{STROJE} uvádí tuto čáru pro kroj a dodává, že Kolberg ho znal i jižněji."]),
                ("Přechod k Łęczycku",
                 ["L. Lissowski (Wisła 1894, s. 269) popisuje u obce Szołajdy přechodný pás.",
                  "O. Kolberg (sv. 22, 1889, s. 12–13) píše, že kroj u Krośniewic a Kłodawy je blízký kujavskému."])]),
            ("Lesní Kujavy", [
                ("Obyvatelé se za Kujavany téměř nepokládali", ["O. Kolberg (sv. 3, 1867, s. 53) to píše o Borowiacích od Sompolna, Brdowa a Przedcze."]),
                ("Část Kujav", [f"{KAM}, s. 93) klade Borowiaky do jihozápadní části lesních Kujav."])]),
            ("Mogilno a Pakość", [
                ("Styk několika krajů",
                 ["S. Kozierowski (1924, podle J. Adamczewského 2002, s. 197) klade k Wylatowu styk hnězdenské, pałucké, kujavské a żbarské země.",
                  f"{KASPRZYK}, s. 265–266): obyvatelé Pakości vidí své město na okraji tří regionů."]),
                ("K Pałukám podle nářečí", ["J. Adamczewski (2002, s. 197–198) nachází pałucké nářečí i u Mogilna a tento úsek hranice Pałuk označuje za nejspornější."])])],
        mapy=["**Tato mapa** má Kujavy jako samostatný kraj; Mogilno je ve Velkopolsku a má šrafu přechodu k Pałukám."],
        vyrez=(["Inowrocław", "Mogilno", ("Włocławek", "Włocławek"), ("Kłodawa", "kolski"), "Skulsk", "Krośniewice", "Baruchowo"], 8),
        ku=[(["Mogilno"], "Pałuky, Kujavy, nebo Hnězdensko"),
            (["Pakość"], "okraj tří regionů podle obyvatel"),
            (["Baruchowo"], "hranice kujavského a mazovského nářečí mezi vesnicemi (Sadkowski 1903)"),
            (["Skulsk", "Wierzbinek", "Przedecz"], "jihozápadní okraj a lesní Kujavy"),
            ([("Kłodawa", "kolski"), "Krośniewice"], "kroj blízký kujavskému (Kolberg 1889)")]),
    dict(
        kod="05_chelminsko_dobrzynsko_lubawsko", cislo="5", nazev="Chełmińsko, Dobrzyńsko a Lubawsko",
        uvod="Tři země na pravém břehu Visly řadí prameny ke Kujavám, k Mazovsku, k Pomoří, nebo je popisují jako smíšené pomezí.",
        nazory=[
            ("Celé území", [
                ("Pokračování Kujav",
                 [f"{FIS}, s. 14) popisuje Chełmińsko a Dobrzyńsko jako přirozené pokračování Kujav.",
                 "Z. Gloger (1900) uvádí, že se dobrzyńská země dřív počítala ke Kujavám.",
                  f"{NITSCH}, s. 49 a 87–89) je spojuje s Kujavami; chełmińsko-dobrzyńské nářečí má za jednotné a s velmi zřetelnými hranicemi."]),
                ("Kujavsko-mazovské pomezí", [f"{KAM}, s. 94) mluví o smíšeném nářečí všech tří zemí."])]),
            ("Dobrzyńsko", [
                ("Uvnitř rozdělené",
                 ["Szeliga (1857, podle Kolberga 1882) má na sever od čáry Lubicz – Kikół – Skrwilno – Okalewo vlastní Dobrzyniaky, na jih lid podobný Mazurům, "
                  "který se ale za Dobrzyniaky pokládá také."]),
                ("K Mazovsku",
                 ["A. Zakrzewski (podle časopisu Wisła 1902, s. 111–112) má Dobrzyniaky v mazurské (mazovské) skupině.",
                  "Mapa makroregionů Národního institutu kultury a dědictví venkova je řadí k Mazovsku (podle Portalu Kujawského 2026)."]),
                ("Vlastní země", [f"{KASPRZYK}, s. 265): soubor z Nasiegniewa odmítá Kujavy a hlásí se k dobrzyńské zemi."])]),
            ("Lubawsko", [
                ("K mazovským nářečím", [f"{GWARY} je uvádí mezi mazovskými."]),
                ("K velkopolským nářečím", ["S. Urbańczyk (podle téhož přehledu) je řadí k velkopolským."]),
                ("Nejednotný kraj", ["Standara (1984, podle blogu Ziemia Lubawska) píše, že nejodlišnější bylo okolí Lubawy."])]),
            ("Chełmińsko", [
                ("Bez vědomí odlišnosti", [f"{KAM}, s. 138) píše, že obyvatelé zvláštní vědomí neměli a byli blízcí Kujavám."])])],
        mapy=["**Mapa makroregionů Národního institutu kultury a dědictví venkova** má podle Portalu Kujawského (2026) Dobrzyńsko u Mazovska, Toruń a Grudziądz u Pomoří.",
              "**Tato mapa** má všechny tři země v jednom kraji Ziemia chełmińska i dobrzyńska."],
        vyrez=(["Toruń", "Chełmno", "Lubawa", ("Lipno", "lipnowski"), "Skrwilno", "Dobrzyń nad Wisłą", "Lidzbark"], 8),
        ku=[(["Kikół", "Skrwilno"], "vnitřní hranice Dobrzyńska (Szeliga 1857)"),
            ([("Lipno", "lipnowski"), "Rypin"], "Dobrzyńsko"),
            (["Chełmno", "Wąbrzeźno", "Toruń"], "Chełmińsko"),
            (["Lubawa", "Nowe Miasto Lubawskie"], "Lubawsko; u Nového Města Lubawského prvky varmijské a mazurské kultury (Kamocki 2021, s. 138)")]),
    dict(
        kod="06_kalisko_prosna", cislo="6", nazev="Kališsko a hranice na Prosně",
        uvod="Kališ patří dějinami k Velkopolsku, leží ale u Sieradzka. V letech 1815–1918 oddělovala řeka Prosna Rusko od Pruska a prameny se liší v tom, "
             "nakolik rozdělila i lidovou kulturu.",
        nazory=[
            ("Kališsko", [
                ("K Velkopolsku",
                 ["O. Kolberg (sv. 23, 1890, s. 42) vidí na vesnicích čistě velkopolský ráz.",
                  "K. Nitsch (podle přehledu nářečí) má kališské nářečí jako jednotku vlastní velkopolštiny.",
                  "A. Fischer (1926, s. 12) píše, že se v okolí Kalisze mluví velkopolsky.",
                  f"{STROJE} klade kališský kroj do jihovýchodního Velkopolska podél Prosny."]),
                ("V oddílu Malopolska", ["J. Karłowicz (1904, s. 116–117) popisuje kališskou gubernii v oddílu o Malopolsku."])]),
            ("Ostrzeszowsko na levém břehu", [
                ("Starší spojení s Wieluńskem",
                 ["O. Kolberg (sv. 23, 1890, s. 22) připomíná, že Kępno, Grabów a Mikstat patřily k wieluńské zemi.",
                  "Z. Gloger (1900) uvádí Ostrzeszów jako okres wieluńské země.",
                  "Z. Stieber (1933, podle přehledu nářečí) nachází na celém Ostrzeszowsku malopolský znak výslovnosti."])]),
            ("Řeka jako hranice", [
                ("Vesnice rozdělilo až dělení Polska",
                 ["Esej místního autora S. Jeziorného (2021) píše, že oba břehy byly dřív jedním společenstvím. Zároveň uvádí, že řeka byla hranicí už od 10. století."])])],
        mapy=["**Tato mapa** má Kališsko ve Velkopolsku. Hranice se Sieradzkem vede podle vojvodství 16. století."],
        vyrez=(["Kalisz", "Turek", "Błaszki", "Ostrzeszów", "Kępno", "Grabów nad Prosną"], 10),
        ku=[(["Kalisz", "Stawiszyn"], "Kališsko; velkopolská čapka u Stawiszyna (Ciszewski 1889)"),
            (["Warta", "Błaszki"], "v Kolbergově oddílu Kaliskie, v 16. století vojvodství sieradzké"),
            (["Grabów nad Prosną", "Mikstat", "Ostrzeszów", "Kępno"], "levý břeh, dříve wieluńská země"),
            (["Kraszewice", "Czajków"], "pravý břeh Prosny")]),
    # --- sever
    dict(
        kod="07_kasuby_slovinci", cislo="7", nazev="Kašubové a Slovinci",
        uvod="Prameny se liší ve třech věcech: kam až Kašubové sahají, zda jde o národopisnou skupinu, nebo národ, a zda byli Slovinci samostatní. "
             "Slovinci byli evangelíci u jezer Łebsko a Gardno; po roce 1945 většinou odešli nebo byli vysídleni do Německa.",
        nazory=[
            ("Slovinci", [
                ("Zvláštní skupina s vlastním jménem", ["A. Hilferding (cesta 1856) píše, že se tak sami nazývali obyvatelé dvanácti vesnic a několika rybářských osad u jezer Łebsko a Gardno. Jejich řeč a kašubštinu má za jedno nářečí."]),
                ("Kašubové, jméno rozšířili badatelé",
                 ["F. Tetzner (1899, s. 7) jméno mezi lidmi nenašel.",
                  "Popis polských zemí (1904, s. 295) píše, že jsou vlastně Kašubové a liší se vyznáním.",
                  "Z. Szultka (2003, s. 11) pokládá jméno Slovinci, ať už pro lid, nebo pro jazyk, za výmysl jazykovědců."]),
                ("Samostatná řeč, stejné jméno mluvčích", ["F. Lorentz (1903, s. 2 a 8–9) odděluje slovinštinu od kašubštiny; mluvčí se podle něj nazývali Kašuby."])]),
            ("Povaha Kašubů", [
                ("Společenství s regionálním jazykem", ["Polský zákon z roku 2005 zná kašubštinu jako regionální jazyk, Kašuby mezi menšinami neuvádí."]),
                ("Národ", ["Tak je chápe spolek Kaszëbskô Jednota (podle A. Jabłońského 2022, s. 169–170)."]),
                ("Etnická či regionální skupina", ["Jako etnickou skupinu uvnitř polského národa je představovali vedoucí Kašubsko-pomořského sdružení po roce 1989 (tamtéž, s. 163)."])]),
            ("Západní okraj", [
                ("Rozšířený až po roce 1945",
                 ["Prameny o poválečném osídlení popisují příchod Kašubů na Bytowsko a Lęborsko.",
                  "A. Hilferding ovšem už roku 1856 uvádí kašubštinu i u obcí Bukowina a Łebunia."]),
                ("Bytowští Kašubové jako zvláštní část", ["W. Wróblewski (2004, s. 232) je odlišuje od sousedních skupin; roku 1950 tvořili domácí na Bytowsku 22 % obyvatel (s. 225)."])])],
        mapy=[f"{KAM_MAPA} má Bytowsko plnou barvou, zatímco okolní kraje osídlené po roce 1945 barví zvláštním odstínem.",
              "**Tato mapa** má Kašuby jako skupinu Pomoří; Bytowsko a Slovince (gmina Smołdzino) vyznačuje šrafou jako stav před rokem 1945."],
        vyrez=(["#Kaszuby", "#Kaszuby bytowskie", "Smołdzino", "Główczyce"], 6),
        ku=[(["Smołdzino"], "vesnice Slovinců (Hilferding, Tetzner, Lorentz)"),
            (["Główczyce"], "Kabatkové, část Kašubů, nebo zvláštní skupina"),
            (["Wicko", "Łeba"], "Kašubové u Łeby (Hilferding 1856)"),
            (["Bytów", "Studzienice", "Tuchomie"], "bytowští Kašubové"),
            (["Cewice", "Czarna Dąbrówka"], "Kašubové hlavně z poválečného osídlení")]),
    dict(
        kod="08_kociewie", cislo="8", nazev="Kociewie",
        uvod="Kociewie se vymezuje v různých rozsazích a řadí se k Pomoří, nebo ke Kujavám. Neshoda je hlavně o jihu kolem Świecie a o západním okraji u Borů.",
        nazory=[("Zařazení", [
            ("Ke Kujavám podle nářečí", [f"{FIS}, s. 14) je uvádí u Kujav, protože tamní nářečí podle něj vytlačilo kašubské."]),
            ("K Pomoří podle tradiční kultury", [f"{STROJE} klade Kociewie na Pomoří a tradiční kulturu oblasti spojuje s pomořskou."])]),
            ("Rozsah", [
                ("Užší", [f"{FIS}, s. 14) jmenuje jen powiat Starogard a část kwidzyńského.",
                "Přehled nářečí gwarypolskie.uw.edu.pl uvádí, že původní Kociewie leželo mezi Skarszewami a Nowem; podle vědomí obyvatel "
                "sahalo jen od Nowé Cerkwi po Królówlas. Širší pojetí vychází z nářečních výzkumů K. Nitsche."]),
                ("Širší, i s okolím Świecie a Tczewa",
                 ["B. Ocieczek a Z. Gierczyk (s. 33) je vymezují na jihu obcemi Łążek, Drzycim a Gruczno, na severu čarou Pszczółki – Trąbki Wielkie, "
                  "na západě obcemi Nowy Wiec, Wysin, Liniewo, Stare Polaszki, Konarzyny, Czarna Woda, Szlachta a Linówek.",
                  f"{STROJE} uvádí powiaty Tczew, Starogard Gdański a Świecie a rozsah kroje ztotožňuje s hranicemi Kociewie.",
                  "Ankety mezi mladými lidmi (A. Łucarz 2013, s. 186): vztah ke Kociewiu uvedlo 25 % dotázaných ve Świeci, podle staršího šetření (K. Chamska a J. Radzewicz 2011) 68 % ve Starogardu a 36 % v Tczewě."]),
                ("Hranice s Kašuby",
                 ["Nadmorski (J. Łęgowski, 1892, s. 25) ji vede podél silnice Gdaňsk – Kościerzyna, od Nowé Karczmy na Karsin a Rytel. "
                  "Kolbudy, Przywidz a Grabowo má na kašubské straně, Lubań a Sobącz na kociewské.",
                  "A. Fischer (1926, s. 15) počítá Lubań a Sobącz ke Kašubům."])])],
        mapy=["**Tato mapa** má Kociewie v širším rozsahu jako skupinu Pomoří, s přechody ke Kašubám a Borům Tucholským."],
        vyrez=(["#Kociewie"], 10),
        ku=[(["Starogard Gdański", "Pelplin"], "jádro ve všech pojetích"),
            (["Świecie", "Jeżewo"], "jih, jen v širším pojetí"),
            (["Tczew"], "severovýchod, jen v širším pojetí"),
            ([("Osiek", "starogardzki"), "Drzycim"], "okraj u Borů Tucholských"),
            (["Stara Kiszewa", "Liniewo"], "okraj u Kašub")]),
    dict(
        kod="09_bory_tucholskie", cislo="9", nazev="Bory Tucholské",
        uvod="Obyvatele borů, Borowiaky, řadí prameny k Pomoří, ke Kujavám i k okraji Velkopolska. Nejasné je také, zda k borům počítat Zabory u Brus. "
             "U Chojnic ležely německé vesnice Kosznajderie.",
        nazory=[("Zařazení", [
            ("Ke Kujavám podle nářečí", [f"{FIS}, s. 14) je uvádí u Kujav a vymezuje čtyřúhelníkem Tuchola – Koronowo – Świecie – Starogard."]),
            ("Mezi Kašuby a Kociewiaky", ["M. Dombrowicz a R. Gotowski (2016, s. 877–878) připomínají, že byli dříve pokládáni za Kašuby nebo Kociewiaky."]),
                                        ("Žádný samostatný nářeční celek",
                                         ["Přehled nářečí gwarypolskie.uw.edu.pl uvádí, že část jazykovědců Bory Tucholské za "
                                          "samostatnou nářeční jednotku neuznává."])]),
            ("Zabory", [
                ("Vlastní kraj mezi Brdou a Czarnou Wodou", ["K. Karasiewicz (1920) tak popisuje středověkou správní oblast Zaborze."]),
                ("Část Kašub", ["Přehledy kašubštiny (J. Treder) počítají Zaboraky ke Kašubům.",
                                "F. Lorentz (podle A. Łosińského 2008, s. 121) vymezil zaborské nářečí farnostmi Leśno, Brusy, "
                                "Swornegacie, Wiele a Czersk.",
                                "Nadmorski (1892, s. 25) zapsal dvojí tvrzení: podle jedněch se kašubsky mluví v Karsinu, podle druhých "
                                "v Czersku, Brusích a Wielu nemluví kašubsky nikdo."])]),
            ("Rozsah Kosznajderie", [
                ("Sedm, deset, nebo až dvacet vesnic", ["T. Marcysiak (2025, s. 127 a 134) ji klade mezi Tucholu, Kamień Krajeński a Chojnice. P. Panske počítal sedm vesnic, M. Semrau "
                 "deset podle nářečí a J. Rink až dvacet."])]),
            ("Jihovýchodní okraj", [
                ("Borowiacký", ["Dombrowicz a Gotowski (2016) řadí k borům Zalesie Królewskie v gmině Świekatowo."])])],
        mapy=["**Tato mapa** má Bory Tucholské jako skupinu Pomoří. Gmina Brusy je u Kašub se šrafou přechodu, Osie a Osieczna mají přechod ke Kociewiu."],
        vyrez=(["#Bory Tucholskie", "Chojnice", "Brusy", "Świekatowo", "Koronowo"], 5),
        ku=[(["Tuchola", "Cekcyn", "Śliwice"], "jádro borů"),
            (["Brusy"], "Zabory: Kašuby, nebo vlastní kraj"),
            (["Chojnice", "Chojnice (gmina wiejska)"], "Kosznajderia a okolí"),
            (["Świekatowo"], "Zalesie Królewskie borowiacké (2016)"),
            (["Koronowo"], "roh Fischerova čtyřúhelníku; u Krajny viz území 10")]),
    dict(
        kod="10_krajna_paluki", cislo="10", nazev="Krajna a Pałuky",
        uvod="U Krajny se prameny liší v tom, zda patří k Velkopolsku, nebo k Pomoří, a kde u Koronowa končí. U Pałuk jde hlavně o Mogilno.",
        nazory=[
            ("Krajna", [
                ("Velkopolská", [f"{FIS}, s. 14) má Krajňany mezi Velkopolany."]),
                ("Přechodná",
                 ["K. Kołatka (s. 191) klade Krajnu na styk Velkopolska a Pomoří.",
                  "Přechodný ráz dokládá i jmény obcí (s. 199): na severu převažuje přípona -sk, na jihu -sko, typické mimo jiné pro "
                  "Velkopolsko.",
                  "Popis polských zemí (1904, s. 205 a 358) píše, že se jejich řeč blíží západopruské."]),
                ("Podle někdejšího nakielského powiatu (okresu)",
                 ["Kołatka (s. 190–191, podle E. Calliera 1886) ji vede po Brdě, koronowských jezerech a dál přes jmenované vesnice.",
                  "Na západě tvoří hranici podle K. Kołatky Gwda, na jihu Noteć, na severu Debrzynka a Kamionka. V człuchowském okrese počítá "
                  "ke Krajně Buku, Drozdowo, Porębu a Stare Gronowo, v bydhošťském jen některé vsi, například Lucim a Mąkowarsko."])]),
            ("Pałuky", [
                ("Mogilno zčásti", ["Popis polských zemí (1904, s. 155–157) počítá mogilenský powiat k Pałukám jen zčásti."]),
                                  ("Celý mogilenský powiat",
                                   ["O. Kolberg (1882, s. 170) počítá k Pałukám powiaty Wągrowiec, Mogilno a Szubin a část hnězdenského."]),
                ("Bez Mogilna", [f"{FIS}, s. 12–13) jmenuje powiat Wągrowiec a části szubińského a chodzieského."]),
                ("Příslušnost Mogilna sporná", ["K. Dziczek a B. Kołsut (2025, s. 127) uvádějí, že pałucký ráz Mogilna bývá zpochybňován."])])],
        mapy=["**Tato mapa** má Krajnu a Pałuky jako skupiny Velkopolska. Złotowsko je vyznačené šrafou jako stav před rokem 1945."],
        vyrez=(["#Krajna", "#Krajna złotowska", "#Pałuki", "Mogilno", "Koronowo"], 6),
        ku=[(["Nakło nad Notecią", "Sępólno Krajeńskie"], "jádro Krajny"),
            (["Koronowo", "Sicienko", "Gostycyn"], "východní okraj Krajny"),
            (["Złotów"], "do roku 1945 v Německu; roku 1950 tvořili domácí na Złotowsku 27 % (Wróblewski 2004)"),
            (["Wągrowiec", "Żnin"], "jádro Pałuk"),
            (["Mogilno", "Barcin"], "okraj Pałuk a Kujav")]),
    dict(
        kod="11_warmie_mazury", cislo="11", nazev="Varmie a Mazury",
        uvod="Dnes se Varmie a Mazury uvádějí jako jeden celek, dějinami, vyznáním i nářečím jde o dvě území. Nejasné je zařazení okolí Ostródy. "
             "Po roce 1945 se velká část obyvatel vyměnila.",
        nazory=[
            ("Jeden, nebo dva kraje", [
                ("Dva kraje",
                 ["K. Nitsch (podle W. Szulowské 2009, s. 239) kreslí hranici varmijské mluvy shodně s historickou hranicí biskupství.",
                  "J. Jasiński (podle Komunikatů Mazursko-Warmińských 1992, s. 397) vidí víc rozdílů než podobností.",
                  "F. Krosta (1875, s. 5) hledá Mazury jen tam, kde nářečím mluví evangelíci."]),
                ("Jeden historický celek", ["S. Achremczyk (tamtéž, s. 398) mluví o jednom historicky uzavřeném regionu."])]),
            ("Okolí Ostródy", [
                ("Přechod k Lubawsku", ["K. Nitsch (1932, podle Szulowské, s. 241–242) popisuje část bez mazuření jako přechod od varmijského nářečí k lubawskému."]),
                ("Mimo Mazury podle obyvatel", ["M. Toeppen (1870, s. V–VII) píše, že se obyvatelé tehdejšího okresu Osterode k Mazurům nepočítali."]),
                ("Mazury jen na jihu", ["Krosta (1875, s. 5) má za mazurský jen jih tohoto okresu."])]),
            ("Varmie", [
                ("Polsky mluvící jih", ["W. Barczewski (1918, podle B. Wolaka 2022, s. 497–502) vyjmenovává 27 farností u Olsztyna a Reszelu."])])],
        mapy=[f"{KAM_MAPA} má Varmii a Mazury šrafou jako smíšené území.",
              "**Tato mapa** má jižní Varmii a Mazury jako dva kraje se šrafou, sever bývalého Východního Pruska jako další."],
        vyrez=(["@Warmia", "@Mazury"], 6),
        ku=[([("Olsztyn", "Olsztyn"), "Gietrzwałd", "Purda"], "jižní Varmie (Barczewski 1918)"),
            (["Ostróda", "Dąbrówno", "Grunwald"], "Ostródsko: Mazury, přechod k Lubawsku, nebo zvlášť"),
            (["Olsztynek"], "pomezí Varmie a Mazur"),
            (["Szczytno", "Mrągowo"], "Mazury"),
            (["Działdowo"], "okraj Mazur podle W. Kętrzyńského (1872)")]),
    dict(
        kod="12_powisle_malborsko_zulawy", cislo="12", nazev="Powiśle, Malborsko a Żuławy",
        uvod="Jméno Powiśle se pro kraj na pravém břehu Visly rozšířilo po plebiscitu roku 1920 a jeho rozsah není ustálený. Żuławy v deltě Visly mají jasnou "
             "krajinnou hranici, po roce 1945 je ale osídlili noví obyvatelé.",
        nazory=[
            ("Rozsah Powiśle", [
                ("Mezi Vislou, Nogatem, Dzierzgoní a Liwou", ["W. Łęga (1933, podle A. Paprot-Wielopolské 2018, s. 314) tak vymezuje malborskou zemi."]),
                ("Od Elblągu po hranici Varmie", ["R. Galon (1953, podle téže práce, s. 315) užívá zeměpisné vymezení."]),
                ("Malbork, Sztum, Kwidzyn a okolí Prabut", ["H. Górnowicz (1980, podle téže práce, s. 315) mluví o gdaňském Powiśli."]),
                ("Souvislé polské osídlení jen na Sztumsku", ["Popis polských zemí (1904, s. 317) klade polské obyvatele až za Liwu; Kwidzyn a Susz popisuje jako skoro německé."])]),
            ("Malbork", [
                ("K Żuławám", ["A. Paprot-Wielopolska (2018, s. 322): tak odpovědělo 70 % dotázaných na Żuławách."]),
                ("K Powiśli", ["Tamtéž: tak odpovědělo 74 % dotázaných na Powiśli."])])],
        mapy=[f"{KAM_MAPA} má okolí Sztumu plnou barvou jako kraj s domácím obyvatelstvem.",
              "**Tato mapa** má Powiśle jako skupinu Pomoří se šrafou. Malbork je v kraji Żuławy i Gdańsk."],
        vyrez=(["#Powiśle", "Malbork", "Nowy Dwór Gdański", "Prabuty", "Susz"], 6),
        ku=[(["Malbork"], "Żuławy, nebo Powiśle"),
            (["Sztum", "Mikołajki Pomorskie"], "domácí obyvatelstvo i po roce 1945"),
            (["Kwidzyn", "Prabuty", "Susz"], "okraj Powiśle"),
            (["Nowy Dwór Gdański", "Nowy Staw"], "Żuławy, nově osídlené po roce 1945")]),
    dict(
        kod="13_zapadni_pomoransko", cislo="13", nazev="Západní Pomořansko",
        uvod="Po roce 1945 se tu obyvatelé téměř úplně vyměnili. Prameny proto popisují buď předválečné německé skupiny, nebo smíšené osídlení po válce.",
        nazory=[("", [
            ("Předválečné skupiny",
             ["Zeměpis Pomořanska (Landeskunde 1909) popisuje kroj Weizackeru kolem Pyrzyc jako mizející a kroj v Jamnu u Koszalina jako nedávno zaniklý."]),
            ("Přerušená tradice",
             ["A. Kwaśniewska (2023, s. 426) píše o přerušené kontinuitě osídlení i předávání kultury."]),
            ("Směs osadníků",
             ["Kwaśniewska (2023, s. 418) uvádí skoro 60 % osadníků ze středního Polska a 22,5 % z východních území.",
              "Piotrowska (1975, s. 113–115) popisuje směs lidí z více než deseti předválečných vojvodství."]),
            ("Obnovené dědictví",
             ["Kwaśniewska (2023, s. 422 a 439–440) popisuje, jak soubory a muzea užívají pyrzycký kroj a jamenské dědictví."])])],
        mapy=[f"{KAM_MAPA} má kraje osadníků jednou barvou a pojmenovává je podle krajů.",
              "**Mapa Atlasu polských lidových krojů (2018)** nechává většinu západu a severu prázdnou.",
              "**Tato mapa** má Západní Pomořansko jako kraj se šrafou."],
        vyrez=(["@Pomorze Zachodnie"], 6),
        ku=[(["Pyrzyce"], "Weizacker, německá skupina do roku 1945"),
            (["Koszalin"], "dnes i s Jamnem, německá skupina do roku 1945"),
            (["Będzino"], "soubor z obce Dobrzyca (Kwaśniewska 2023)")]),
    # --- Slezsko a západ
    dict(
        kod="14_zaglebie_horni_slezsko", cislo="14", nazev="Dąbrowská pánev a Horní Slezsko",
        uvod="Hranice Slezska a Malopolska vede po řekách Brynici a Přemši. Prameny se liší v tom, kam až sahá Dąbrowská pánev (Zagłębie) a nakolik se v ní "
             "projevuje slezský vliv. Malopolské znaky nářečí se objevují i na slezské straně.",
        nazory=[
            ("Dąbrowská pánev", [
                ("Malopolská bez slezského vlivu", ["M. Walancik (2018, s. 126–127) ji řadí k malopolské skupině."]),
                ("Malopolská se slezskými prvky", ["Táž práce (s. 127 a 138) uvádí slezská slova a kroj smíšený ze siewierského a slezského."]),
                                                 ("Smíšené pomezí",
                                                  ["M. Lipok-Bierwiaczonek (2008) popisuje smíšené znaky v osvětimské a "
                                                   "będzińsko-siewierské zemi. Osvětimsko patřilo ke Slezsku do roku 1453, Siewiersko do "
                                                   "roku 1443."]),
                ("Čtyři různě široká vymezení", ["Walancik (s. 125–126, podle Kaczmarka 2015) rozlišuje nejužší až velmi široké pojetí."])]),
            ("Východ Slezska", [
                ("Původně malopolské pomezí",
                 [f"{GWARY} uvádí u Mysłowic, Pszczyny, Katovic, Chorzowa a Tarnovských Hor původní malopolské znaky; vysvětluje je připojením ke Slezsku kolem roku 1188 "
                  "a krakovskou diecézí do roku 1821.",
                  "A. Fischer (1926, s. 12) nachází malopolské znaky v pásu Pszczyna – Bytom – Lubliniec."]),
                ("Slezské", ["Týž přehled píše, že dnes na tomto území převládají slezské znaky."])]),
            ("Siewierz", [
                ("Mezi oběma zeměmi", ["Zeměpisný slovník (sv. 10, 1889) popisuje kraj od roku 1337 jako těšínský, od 15. století jako statek krakovských biskupů a roku 1790 připojený k Polské koruně."])])],
        mapy=["**Tato mapa** má Dąbrowskou pánev jako skupinu Malopolska, hranice vede po Brynici."],
        vyrez=(["#Zagłębie Dąbrowskie", "Katowice", "Tarnowskie Góry", "Pszczyna", "Mikołów", "Woźniki"], 4),
        ku=[(["Sosnowiec", "Będzin", "Dąbrowa Górnicza"], "nejužší pojetí pánve"),
            (["Siewierz", "Czeladź"], "biskupský statek do roku 1790"),
            (["Sławków", "Psary", "Mierzęcice", "Ożarowice"], "jen v širších pojetích"),
            (["Mysłowice", "Katowice", "Chorzów", "Pszczyna", "Tarnowskie Góry"], "slezská strana s malopolskými znaky")]),
    dict(
        kod="15_horni_slezsko_moravci", cislo="15", nazev="Členění Horního Slezska a Moravci",
        uvod="Horní Slezsko dělí prameny podle kroje a podle nářečí a tato členění se nekryjí. U české hranice žili Moravci, jejichž obce se dají vymezit podle řeči, "
             "podle diecéze, nebo podle toho, za koho se lidé sami měli.",
        nazory=[
            ("Kroje a nářečí", [
                ("Krojové oblasti",
                 ["I. Kaczmarzyk (2023, s. 219–221) uvádí mimo jiné kroj rozbarský, pszczynský, ratibořský, opolský a oleský.",
                  f"{STROJE} popisuje ratibořský kroj i na Hlubčicku a v části Rybnicka.",
                  "Týž přehled vede meze rozbarského kroje po Brynici, Přemši a Malé Panvi a na jihu po Mikołów a Mysłowice. Oleský "
                  "klade od Olesna po Sternalice a Wichrów."]),
                ("Nářeční skupiny", [f"{GWARY} jmenuje Goloky na Prudnicku, Bojoky na Kozielsku a Kobylorze na Strzelecku."])]),
            ("Moravci", [
                ("Podle vlastního vědomí",
                 ["M. Kowalski (2016, s. 121) má v tabulce 37 moravských vesnic; jsou v ní i Tworków a Bieńkowice, jejichž obyvatelé se podle K. Dejny k Moravcům nehlásili (s. 118). Raków, Tłustomosty, Sułków a Dzielów mluvily slezsky, za Moravce se ale měly (s. 117)."]),
                ("Podle lašského nářečí",
                 ["K. Dejna (1949, podle Kowalského, s. 118) počítá k lašskému nářečí i Tworków a Bieńkowice, které se s Moravci neztotožňovaly."]),
                ("Podle sčítání a jazyka",
                 ["J. Partsch (1896, s. 365) vede hranici moravštiny a polštiny podél Cyny k Bohumínu.",
                  "J. Vyhlídal (1900, s. 22) uvádí směrem k Hlubčicům 25 osad, kde se tehdy ještě mluvilo česky."])])],
        mapy=["**Tato mapa** vyznačuje Moravce po vesnicích podle Kowalského; na Hlubčicku jako stav do roku 1945. Tworków a Bieńkowice mají šrafu přechodu. "
              "Krojové oblasti nekreslí, protože prameny uvádějí jen slovní meze, ne výčty obcí."],
        vyrez=(["#Morawcy", "#Morawcy (do 1945)", "#Głubczyckie", "k:Tworków"], 6),
        ku=[(["#Morawcy"], "moravské vesnice (Kowalski 2016)"),
            (["k:Tworków", "k:Bieńkowice"], "lašské nářečí, s Moravci se neztotožňovaly"),
            (["k:Raków|głubczycki", "k:Tłustomosty", "k:Sułków", "k:Dzielów"], "slezské nářečí, za Moravce se měly"),
            (["k:Baborów"], "lašské nářečí (Dejna 1949)")]),
    dict(
        kod="16_barycz_chazaci", cislo="16", nazev="Západní okraj slezského nářečí, Barycz a Chazáci",
        uvod="Slezské nářečí se v Dolním Slezsku stahovalo k východu a jeho zbytky zůstaly i na velkopolské straně. Chazáci u Rawicze pocházejí ze Slezska, "
             "žijí ale ve Velkopolsku. O údolí Baryczy prameny píšou jako o hranici, nebo jako o samostatném území.",
        nazory=[
            ("Chazáci", [
                ("Slezští osadníci ve Velkopolsku",
                 ["Průvodce muzea v Rawiczi (M. Hamielec a A. Miara 2022) popisuje několik vesnic založených slezskými osadníky v 16. a 17. století.",
                  "O. Kolberg (1876, s. 154–155) uvádí Chazáky ve velkopolském svazku."]),
                ("Střední a okrajové vesnice",
                 ["Hamielec a Miara (s. 4) k nim počítají střed (Zielona Wieś, Stwolno, Wydawy, Zawady, Ugoda, Łąkta) i vesnice, které jazykovědci pokládají za okrajové nebo pozdější "
                  "(Kubeczki, Niedźwiadki, Sworowo, Podborowo, Drogi, Ostoje, Szkaradowo, Chojno).",
                  "Z. Majerowicz (2025, s. 166) má stejný střed a jedenáct pozdních vesnic: proti Hamielcovi a Miarovi přidává Słupii Kapitulnou, Golejewko, Golejewo a Ostrobudki "
                  "a vynechává Drogi."]),
                ("Chojno k nim nepatří", ["Majerowicz (2025, s. 176) cituje čtenáře místního tisku, podle kterého se chazácké zvyky do Chojna dostaly jen sňatky."]),
                ("Jméno od sousedů", ["Podle Hamielce a Miary (s. 5) si místní říkali Leśnioci nebo Leśniaci; jméno Chazáci odmítá i místní píseň."])]),
            ("Barycz", [
                ("Hranice nářečí", ["B. Osowski (2019, s. 136) ji uvádí jako přírodní překážku mezi Velkopolskem a krajem na jih od řeky, a to do poloviny 19. století."])]),
            ("Dosah polštiny", [
                ("Ústup během 19. století",
                 ["J. Partsch (1896, s. 364–365) klade hranici kolem roku 1790 k poledníku Vratislavi, roku 1890 k Sycowu, Międzyborzi a Namysłowu."]),
                ("Slezské nářečí až po Chwalim", [f"{GWARY} uvádí Chwalim jako krajní bod do začátku 20. století a zbytky nářečí u Leszna, Rawicze a Sycowa."])])],
        mapy=["**Tato mapa** má Chazáky jako skupinu Velkopolska. Údolí Baryczy zvlášť nevyznačuje."],
        vyrez=(["#Chazy", "Milicz", "Syców", "Międzybórz", "Odolanów", "Namysłów"], 6),
        ku=[(["k:Zielona Wieś|rawicki", "k:Stwolno|rawicki", "k:Wydawy|rawicki", "k:Zawady|rawicki", "k:Ugoda|rawicki"], "vesnice Chazáků (Kolberg 1876), střed (Hamielec a Miara 2022)"),
            (["k:Kubeczki|rawicki", "k:Niedźwiadki|rawicki", "k:Sworowo|rawicki"], "vesnice Chazáků (Kolberg 1876), okraj (Hamielec a Miara 2022)"),
            (["k:Sowy|rawicki"], "vesnice Chazáků (Kolberg 1876)"),
            (["k:Łąkta|rawicki"], "střed (Hamielec a Miara 2022)"),
            (["k:Ostoje|rawicki", "k:Szkaradowo|rawicki", "k:Chojno|rawicki"], "okraj (Hamielec a Miara 2022)"),
            (["k:Golejewko|rawicki", "k:Golejewo|rawicki", "k:Słupia Kapitulna|rawicki", "k:Ostrobudki|rawicki"], "okraj jen u Majerowicz (2025)"),
            (["k:Sikorzyn|rawicki"], "leží mezi vesnicemi Chazáků, výčty ji neuvádějí"),
            (["Milicz"], "údolí Baryczy, roku 1890 německy mluvící okres"),
            (["Syców", "Międzybórz"], "polsky mluvící okolí ještě roku 1890 (Partsch 1896)")]),
    dict(
        kod="17_tesinske_slezsko", cislo="17", nazev="Těšínské Slezsko",
        uvod="Prameny tu rozlišují Lachy, Valachy, Jacky a Goraly. Neshodují se v tom, zda jsou Valaši Goralé a zda Jackové tvoří samostatnou skupinu. "
             "Od roku 1920 území dělí státní hranice.",
        nazory=[
            ("Valaši", [
                ("Skupina odlišná od Goralů",
                 ["Zeměpisný slovník (sv. 1, 1880, s. 699–700) dělí lid na Goraly, Valachy a Lachy a píše, že goralské vesnice přejímají valašské zvyky.",
                  "M. Lipok-Bierwiaczonek (2018) uvádí Lachy, Valachy a slezské Goraly.",
                  "Také H. Rusek (s. 43) jmenuje vedle slezských Goralů Valachy, zvané i Dulané, a slezské Lachy. Valachy klade do "
                  "beskydských vsí."]),
                ("Pojmenování od sousedů", ["J. Vyhlídal (1900, s. 30) píše, že si Lach a Valach tak říkají navzájem."]),
                                          ("Pastevci, kteří splynuli s místními",
                                           ["K. D. Kadłubiec (2021, s. 14–15) píše, že se valašští pastevci od 16. století usazovali a "
                                            "splývali s místním obyvatelstvem."])]),
            ("Jackové", [
                ("Samostatní měšťané Jablunkova", ["Zeměpisný slovník (sv. 1, 1880) je odlišuje od sousedů a dodává, že jméno berou jako urážku.",
                                                   "Jablunkovský tkadlec A. Sikora v 19. století jméno naopak užil ve verších pochvalně "
                                                   "(Kadłubiec 2021, s. 22)."]),
                ("Goralský rod", ["Týž slovník (sv. 3, 1882, s. 345–346, podle W. Pola 1851) je nazývá goralským rodem, který obývá městečko Jablunkov; mezi čtyřmi hlavními rody je nejmenuje."])]),
            ("Brenna", [
                ("Goralská", [f"{REIN}, s. 250) ji má na severní hranici Goralů. Ke Goralům ji počítá i zeměpisný slovník (sv. 3, 1882, s. 345–346, podle W. Pola 1851)."])]),
            ("Kroj za řekou Białou", [
                ("Pozdější rozšíření těšínského kroje", ["T. Król (2024, s. 248–250) ho dokládá v Dankowicích až po první světové válce; v Bestwině ho vedoucí souboru pokládá za cizí."])])],
        mapy=["**Tato mapa** má polskou část Těšínska jako kraj a v ní slezské Goraly (Wisła, Istebna, Brenna). Českou část popisují mapy Moravy a Česka."],
        vyrez=(["@Śląsk Cieszyński", "Bestwina"], 5),
        ku=[(["Istebna", "Wisła"], "slezští Goralé"),
            (["Brenna"], "Goralé (Pol 1851, Reinfuss 1946), u Valachů"),
            (["Ustroń"], "pomezí Goralů a Valachů"),
            (["Cieszyn", "Skoczów"], "Valaši a těšínský kroj"),
            (["Bestwina"], "těšínský kroj za Białou (Król 2024)")]),
    dict(
        kod="18_babimojsko_lubussko", cislo="18", nazev="Babimojsko a Lubušsko",
        uvod="V dnešním Lubušském vojvodství zůstalo po roce 1945 několik domácích polských vesnic. Prameny se liší v tom, zda měly jeden kroj a odkud jejich "
             "obyvatelé přišli. Sporné je i samo jméno Lubušsko.",
        nazory=[
            ("Jméno a příslušnost", [
                ("Součást historického Velkopolska", ["A. Słabig (2023, s. 171) tak popisuje kulturu Babimojska a Międzyrzecka; jejich kroj byl v atlasu nazván lubuský."]),
                ("Nové jméno pro různá území", ["Týž autor (s. 165) píše, že historické jméno lubuské země patří jen malé části dnešního kraje."]),
                ("Region Kozła", ["Sdružení obcí tohoto jména (podle K. Zielińské 2021, s. 37) mluví o kulturně celistvém území, které roku 1920 rozdělila hranice."])]),
            ("Původ obyvatel", [
                ("Slezané v Chwalimi", ["T. Lewaszkiewicz (2019, s. 92) uvádí, že tu odedávna mluvili slezsky; osadníci přišli v polovině 17. století ze Slezska nebo z Lužice."]),
                ("Evangeličtí „Wendové“", ["O. Kolberg (1876, s. 8–9) píše, že se tu usadili po švédských válkách a drželi se odděleně od Němců; jejich vlastní nářečí bylo blízké polštině."]),
                ("Možný dolnolužický podíl", ["Lewaszkiewicz (2019, s. 91) ho uvádí jen jako domněnku, a to pro Kramsko, Podmokle, Dąbrówku, Chwalim, Bukówiec Górny a okolí."])])],
        mapy=[f"{KAM_MAPA} má Babimojsko jako ostrůvky plnou barvou, část Lubušska šrafou.",
              "**Tato mapa** má Lubušsko jako kraj se šrafou a v něm jménem Babimojsko."],
        vyrez=(["Babimost", "Zbąszynek", "Kargowa", "Zbąszyń", "Międzyrzecz", "Siedlec"], 6),
        ku=[(["#Babimojszczyzna"], "domácí polské vesnice"),
            (["Kargowa"], "obec Chwalim: slezské, nebo vlastní nářečí"),
            (["Siedlec", "Zbąszyń", "Trzciel"], "Region Kozła")]),
    dict(
        kod="19_dolni_slezsko", cislo="19", nazev="Dolní Slezsko",
        uvod="Německé obyvatelstvo po roce 1945 odešlo nebo bylo vysídleno a s ním zanikly krajové kroje a nářečí. Prameny proto popisují buď předválečné členění, nebo osadníky a nově "
             "vytvořený kroj.",
        nazory=[
            ("Před rokem 1945", [
                ("Členění podle německých nářečí",
                 ["W. von Unwerth (1908, s. 5–6) rozlišuje nářečí kladské, horské, lužicko-slezské a severní skupiny u Hlohova a Zielone Góry."]),
                ("Pozvolný přechod mezi horami a nížinou", ["J. Partsch (1896, s. 374) píše o širokém přechodném pásmu."]),
                ("Krojové oblasti", ["I. Kaczmarzyk (2023, s. 219) uvádí podle výstavy muzea v Bytomi kroj vratislavský, kladský, valbřišský, jelenohorský, krkonošský a niský."]),
                ("České vesnice", ["Partsch (1896, s. 366–367) je uvádí na západě Kladska a u Strzelina."])]),
            ("Po roce 1945", [
                ("Přerušená tradice a nový kroj", ["A. Kurpiel (2025, s. 298–299) popisuje dolnoslezský kroj zavedený v 50. letech podle vzoru ze Szklarské Poręby."]),
                ("Přivezené tradice", [f"{KASPRZYK}, s. 266) mluví o regionalismu, který si osadníci přivezli."])])],
        mapy=[f"{KAM_MAPA} má kraj mezi oblastmi osadníků.",
              "**Tato mapa** má Dolní Slezsko jako kraj se šrafou bez vnitřního členění."],
        vyrez=(["@Dolny Śląsk"], 5),
        ku=[(["Szklarska Poręba"], "vzor poválečného dolnoslezského kroje"),
            (["Kudowa-Zdrój"], "české vesnice na západě Kladska"),
            (["Strzelin"], "české vesnice, mimo jiné Husinec (Gęsiniec)"),
            (["Kłodzko"], "kladské nářečí a kroj")]),
    # --- východ
    dict(
        kod="20_lublinsko", cislo="20", nazev="Lublinsko",
        uvod="Prameny řadí Lublinsko k Malopolsku, nebo ho popisují jako přechod mezi Malopolskem, Mazovskem a Rusí. Zvlášť se ptají, kam sahal krzczonowský kroj.",
        nazory=[
            ("Zařazení", [
                ("Část Malopolska",
                 ["O. Kolberg (Lubelskie I, 1883, s. 1 a 21) ho popisuje jako část Malopolska; rolníci bývalých okresů Lublin a Zamość a části Krasnystawska se podle něj tělesnými rysy málo liší od rolníků na Sandoměřsku a Krakovsku."]),
                ("Styk nářečí",
                 ["M. Łesiów (1994, s. 33) mluví o styku malopolských a mazovských nářečí s ukrajinskými."]),
                ("Dvě části podle Wieprze",
                 ["Přehled nářečí gwarypolskie.uw.edu.pl klade mezi Vislu a Wieprz východní okraj malopolských nářečí. Západní mez "
                  "mladšího pomezí vede v severní části po Wieprzi; K. Dejna je k polským nářečím nepočítal."]),
                ("Čistá polština u Milejowa", ["Kolberg (1883, s. 23, podle E. Chłopického 1880) tu chválí vzorně čistou polštinu; jen protažený přízvuk připomíná Rusíny za Wieprzem."])]),
            ("Kroje", [
                ("Více místních krojů", ["Kolberg (1883, s. 36–40) popisuje zvlášť Lublin, Kurów, Zawieprzyce, Rybczewice a Turobin; jméno krzczonowský neužívá."]),
                                       ("Krzczonowský kroj podle farností",
                                        ["Přehled krojů strojeludowe.net ho klade do farnosti Krzczonów a zčásti do sousedních Bychawa, "
                                         "Bychawka a Częstoborowice.",
                                         "J. Świeży (1952, podle M. Kowalika 2024, s. 231) počítá s územím farnosti na přelomu 19. a 20. "
                                         "století."])])],
        mapy=["**Tato mapa** má Lublinsko jako samostatný kraj podle lublinského vojvodství 16. století, navíc s okolím Krasnegostawu a Zamośće, které k němu nepatřilo; krzczonowský kroj nevyznačuje, protože prameny uvádějí jeho rozsah jen po farnostech."],
        vyrez=(["@Lubelszczyzna"], 5),
        ku=[(["Krzczonów"], "středisko krzczonowského kroje"),
            (["Milejów", "Puchaczów"], "východní okraj"),
            (["Kurów", "Końskowola"], "burá sukmana bez límce (Kolberg 1883)"),
            (["Rybczewice", "Turobin"], "bílé plátěné oblečení, vedle něj hnědá sukmana (Kolberg 1883)")]),
    dict(
        kod="21_chelmsko_hrubesovsko", cislo="21", nazev="Chełmsko a Hrubešovsko",
        uvod="Do let 1944–1947 tu vedle sebe žili Poláci a východní Slované, kterým prameny říkají Rusíni, Malorusové nebo Ukrajinci. Prameny se liší v tom, "
             "zda jde o část Rusi, Malopolska, nebo o přechodný pás. Vyznání, řeč a národnost se tu nekryly.",
        nazory=[
            ("Zařazení", [
                ("Chełmská Rus", ["O. Kolberg (Chełmskie I, 1890, s. 1) tak kraj nazývá a uvádí v něm hustě rozseté polské osady."]),
                ("Smíšený pás bez ostré hranice",
                 ["Kolberg (1890, s. 42) popisuje pás smíšených vesnic u Radzynia, Krasnegostawu a Turobina.",
                  "A. Zakrzewski (Wisła 1888, s. 188) píše, že u východních okresů je těžké rozhodnout, zda patří k polskému, nebo rusínskému národopisnému území."])]),
            ("Západní mez východoslovanské řeči", [
                ("Po Lublin a Szczebrzeszyn", ["P. J. Šafařík (1842, podle A. Sobolevského 1910, s. 9) ji vede přes Drohiczyn, Łosice, Radzyń a poblíž Lublinu k Szczebrzeszynu."]),
                ("Východně od Zamośće a Krasnegostawu", ["W. Kuraszkiewicz (1932, podle Łesiówa 1994, s. 34) ji klade dál na východ."])]),
            ("Vyznání a národnost", [
                ("Podle vyznání",
                 ["P. Čubinskij (1872, s. 364–374) vyjmenovává 1277 osad; u 695 převažovali uniaté. Šlo o úřední ruskou výpravu.",
                  f"{SCITANI} 4): v gmině Mieniany bylo 80 % pravoslavných."]),
                ("Podle národnosti", [f"{SCITANI} 4): v téže gmině uvedlo rusínskou národnost 63 %, v gmině Dziekanów jen 9 % při 43 % pravoslavných."])])],
        mapy=[f"{KAM_MAPA} má chełmskou a hrubešovskou skupinu jménem i pro dnešek.",
              "**Tato mapa** má Chełmsko jako kraj bez šrafy; vysídlení východoslovanských obyvatel v letech 1944–1947 popisuje jen v textu."],
        vyrez=(["@Chełmszczyzna"], 5),
        ku=[(["Hrubieszów (gmina wiejska)", "Mircze", "Dołhobyczów", "Horodło"], "roku 1921 vysoký podíl pravoslavných"),
            (["Sawin"], "popis kroje (Kolberg 1890)"),
            ([("Chełm", "Chełm"), "Tomaszów Lubelski"], "střediska kraje"),
            (["Krasnystaw", "Szczebrzeszyn"], "západní mez řeči podle různých pramenů")]),
    dict(
        kod="22_podlasi", cislo="22", nazev="Podlasí",
        uvod="Mazovské osídlení od západu se tu setkalo s východoslovanským. Prameny se liší v poloze hranice i v tom, zda je řeč na jih od Narwi běloruská, nebo "
             "ukrajinská. Vyznání, řeč a národnost se nekryjí.",
        nazory=[
            ("Hranice polské a východoslovanské řeči", [
                ("Pás smíšených vesnic", ["J. Jaroszewicz (1848, podle Zakrzewského, s. 314) a A. Zakrzewski (Wisła 1889, s. 309) popisují přechodný pás u Bielsku Podlaského a jmenují jeho vesnice."]),
                ("Oblouk Wasilków – Boćki – Siemiatycze – Międzyrzec", ["Tak ji vede autor podepsaný St. Sw. (1887, podle Zakrzewského, s. 314)."]),
                ("Dál na východ", ["Z. Gloger (1869) ji klade za Boćki a Białystok; Zakrzewski (s. 314–315) to odmítá."]),
                ("Suchowola – Knyszyn – Suraż – Narew", ["J. Karskij (1903, s. 9–10) tak vede hranici běloruštiny."])]),
            ("Řeč mezi Bugem a Narwí", [
                ("Ukrajinská", ["Zakrzewski (1889, s. 324) ji pokládá za ukrajinskou podle hlavních znaků výslovnosti."]),
                ("Převážně ukrajinská, místy přechodná", ["E. Sadanowicz (2018, s. 100) podle nářečního atlasu uvádí ze 42 vesnic 20 s ukrajinským nářečím a 5 s běloruským."]),
                ("„Po prostemu“ a „po swojemu“", ["Tak ji nazývají sami mluvčí (Zakrzewski 1889, s. 325; G. Augustyniak-Żmuda 2025)."])]),
            ("Národnost", [
                ("Bělorusové", ["Podle A. Jekaterynczuka (2019, s. 26) tak úřady po válce vedly všechny pravoslavné.",
                                "Ve sčítání 2021 uvedlo běloruskou národnost v gmině Czyże 42,6 % obyvatel."]),
                ("Ukrajinci", ["Ukrajinské hnutí je tu podle Jekaterynczuka až od 90. let 20. století; roku 2021 se k Ukrajincům v téže oblasti hlásilo jen několik procent."])])],
        mapy=["**Tato mapa** má Podlasí se Suwalskem jako jeden kraj a na východě šrafou smíšené pásmo; ke jménům národností se nevyjadřuje."],
        vyrez=(["Białystok", "Hajnówka", "Siemiatycze", "Boćki", "Terespol", "Kodeń", "Knyszyn", "Międzyrzec Podlaski"], 8),
        ku=[(["Orla", "Czyże", "Dubicze Cerkiewne"], "roku 2021 nejvyšší podíl běloruské národnosti"),
            (["Boćki", "Wasilków", "Siemiatycze"], "body na hranici řeči (1887)"),
            (["Knyszyn", "Suraż", "Choroszcz"], "body na hranici podle Karského"),
            (["Milejczyce", "Kleszczele"], "vysoký podíl pravoslavných"),
            (["Rudka"], "roku 1921 skoro bez pravoslavných")]),
    dict(
        kod="23_suwalsko_sejnensko", cislo="23", nazev="Suwalsko a Sejnensko",
        uvod="Od západu sem přicházeli Mazuři (z Mazovska), od severovýchodu Litevci a od jihovýchodu Bělorusové. Litevské vesnice leží kolem Puńska a Sejn.",
        nazory=[
            ("Litevské vesnice", [
                ("Podle řeči a národnosti",
                 ["E. Volter (1901, s. 32–93) uvádí řeč a národnost po obcích; v Romanowcích mluvili litevsky i lidé vedení jako Poláci.",
                  f"{SCITANI} 5): v gmině Krasnowo žilo 1 931 Litevců a v gmině Sejwy 1 689."]),
                ("Dnešní většina jen v Puńsku", ["Sčítání 2002 (D. Górecki 2014, s. 574–575): v gmině Puńsk 75 % Litevců, v gmině Sejny 19 %."])]),
            ("Polská nářečí", [
                ("Východ severokresový, západ mazurský", ["T. Zdancewicz (podle L. Bednarczuka 2017, s. 101–102) vede hranici přes Rutku-Tartak, Szypliszki a Giby.",
                                                          "Přehled nářečí gwarypolskie.uw.edu.pl vede hranici mazuření od Puńska přes "
                                                          "Krasnopol k Augustovskému pralesu."]),
                ("Východní větev Mazurů", ["A. Zakrzewski (Wisła 1888, s. 190) tak zařazuje augustovský lid.",
                                           "A. Fischer (1926, s. 18 a opravy na konci knihy) uvádí v augustowském okrese zvláštní "
                                           "skupinu, augustowské Mazury."])]),
            ("Lipsk", [
                ("Bělorusky mluvící", ["Volter (1901, s. 92–93) uvádí bělorusky mluvící obyvatele vedené jako Poláci.",
                                       "J. Karskij (1903, s. 9) vede hranici běloruštiny Augustovským kanálem."])])],
        mapy=["**Tato mapa** má Suwalsko společně s Podlasím; litevské vesnice zvlášť nevyznačuje."],
        vyrez=(["Puńsk", "Sejny", ("Suwałki", "Suwałki"), "Augustów", "Lipsk", "Rutka-Tartak"], 6),
        ku=[(["Puńsk"], "litevská většina (1901–2002)"),
            (["Sejny", "Sejny (gmina wiejska)", "Szypliszki", "Krasnopol"], "litevské vesnice vedle polských"),
            (["Giby"], "severokresová polská nářečí (z bývalého severovýchodu Polska)"),
            (["Lipsk"], "běloruská řeč kolem roku 1900")]),
    dict(
        kod="24_kurpie_jihozapad", cislo="24", nazev="Jihozápadní hranice Kurpí",
        uvod="Prameny vedou jihozápadní hranici lesního kraje Kurpí buď po řece Omulew, nebo až po Orzyc. Mezi oběma řekami ležel pruh šlechtických vesnic.",
        nazory=[("", [
            ("Po Orzyc",
             ["L. Krzywicki (1892, s. 536) píše o souvislém území od Orzyce po Pisu a vypisuje vesnice.",
              "A. Dobroński (1993, s. 78), M. Nowotka (1996, s. 30) i H. Samsonowicz (1991, s. 8) vedou západní hranici po Orzyci.",
              "Přehled nářečí gwarypolskie.uw.edu.pl klade Kurpie mezi Orzyc a Pisu, na jihu po Narew mezi ústím Pisy a Omulwi."]),
            ("Rozdělené šlechtickým pruhem", ["Krzywicki (1892, s. 531–532) uvádí na pravém břehu Omulwi šlechtický majetek; rolníci se tam podle něj od Kurpiů neliší."]),
                                            ("Na jihozápadě Omulew, na západě Orzyc",
                                             ["Přehled krojů strojeludowe.net vede hranici kroje na jihozápadě po dolní Omulwi a na "
                                              "západě po střední Orzyci."]),
            ("Jen část gmin na západě", ["A. Zakrzewski (Wisła 1887, s. 75) jmenuje po šetření na místě 41 vesnic v gminách Baranowo, Jednorożec a Zaremby."]),
            ("Až k Makowu a Różanu", ["W. Pol (1869) podle Zakrzewského (s. 74), který to odmítá."])])],
        mapy=["**Mapka Z. Glogera (1869)** má podle Zakrzewského (1887, s. 74–75) větší území, než dokládá jeho šetření.",
              "**Tato mapa** vyznačuje Kurpie po vesnicích podle soupisů z 19. století a novějších prací."],
        vyrez=(["#Kurpie Zielone", "Maków Mazowiecki", "Różan"], 4),
        ku=[(["k:Baranowo", "k:Jednorożec", "k:Parciaki"], "mezi Omulwí a Orzycem, v obou soupisech z 19. století"),
            (["Maków Mazowiecki", "Różan"], "jen v širokém pojetí W. Pola"),
            (["Kadzidło", "Myszyniec"], "jádro Kurpí")]),
    dict(
        kod="25_garwolin_kolbielsko", cislo="25", nazev="Okolí Garwolina a Kołbielska",
        uvod="Kraj jihovýchodně od Varšavy řadí prameny k Mazovsku i k Podlasí. Rozsah kołbielského kroje popisují většinou jen obecně.",
        nazory=[
            ("Zařazení", [
                ("K Mazovsku",
                 ["K. Sornat (2018, s. 139–140) popisuje Kołbielsko jako jihovýchodní Mazovsko; opírá se i o členění nářečí K. Nitsche a A. Kowalské.",
                  "Z. Gloger (1900) uvádí Garwolin v czerské zemi Mazovska."]),
                ("Podlasané", ["S. Ulanowska (1884, podle O. Kolberga, Mazowsze III, 1887, s. 24) píše, že se lidé u Parysowa, Garwolina a Żelechowa nazývali Podlasany, ne Mazury.",
                  "Kolberg to v poznámce vysvětluje zařazením do podlaského vojvodství; vlastní Podlasany klade až k Siedlcům, Sokołowu a Drohiczynu."]),
                ("Powiślaci",
                 ["A. Fischer (1926, s. 18) píše, že se tak nazývají obyvatelé okolí Garwolina a Żelechowa.",
                  "A. Błachowski (1973, s. 19) má Powiśle garwolinské mezi Vislou, Świdrem a Wilgou za samostatnou oblast."])]),
            ("Rozsah Kołbielska a jeho kroje", [
                ("Mezi Otwockem, Mińskem Mazowieckým a Garwolinem", ["Sornat (2018, s. 140) to uvádí podle gminy Kołbiel; jméno regionu se podle téže práce (s. 140–141) úředně ujalo až po druhé světové válce.",
                  "K. Braun (1999, s. 46) klade region mezi stejná města a Vislu a rozlišuje v něm kroj kołbielský a garwolinský; garwolinský zanikl mezi válkami."]),
                ("Kraj kolem Kołbiele a Siennice", ["A. Błachowski (1973, s. 19–20) ho klade na východ od Świdru a jmenuje střediska lidové tvorby, hlavně tkaní. Rozsah kroje po vesnicích neuvádí.",
                                                    "Přehled krojů strojeludowe.net vede jižní hranici kołbielského kroje po Wilze, na "
                                                    "východě obloukem před Wiśniewem, Kałuszynem a Jeruzalem."])])],
        mapy=["**Tato mapa** má celý kraj v Mazovsku; Kołbielsko vyznačuje po vesnicích podle Błachowského."],
        vyrez=(["#Kołbielskie", "Garwolin", "Parysów", "Osieck", "Mińsk Mazowiecki", "Otwock"], 5),
        ku=[(["Kołbiel", "k:Siennica|miński"], "jádro Kołbielska (Błachowski 1973)"),
            (["k:Glinianka|otwocki", "k:Wola Ducka|otwocki"], "středisko lidové tvorby Kołbielska (Błachowski 1973)"),
            (["Garwolin", "Parysów"], "sami se nazývali Podlasany (Ulanowska 1884)")]),
    # --- Karpaty
    dict(
        kod="26_gorale_severni_hranice", cislo="26", nazev="Severní hranice Goralů",
        uvod="Mezi Goraly a Krakovany leží pás přechodných skupin: Kliščáci, Zagórzané a několik skupin Lachů. Prameny se liší v tom, které vesnice jsou ještě "
             "goralské. Část jmen zavedli až badatelé nebo vznikla jako přezdívka.",
        nazory=[
            ("Kde Goralé na severu končí", [
                ("Hranice od Szczyrku po Łącko, severně od ní přechodný pás",
                 [f"{REIN}, s. 250–251) vede hranici pro konec 19. století mimo jiné přes Szczyrk, Pietrzykowice, Krzeszów, Suchou, Maków, Trzebunii, Pcim, Kasinu Wielkou, Jurków a Łącko.",
                  "Severně od ní má přechodný pás, například Wilkowice, Łodygowice, Targanice, Ponikiew, Mucharz, Stryszów, Harbutowice, Dobrou a Słopnice. Domnívá se, že byl původně goralský."]),
                ("Dál na sever", [f"{POL}) a S. Udziela (podle Reinfusse) počítají ke Goralům i velkou část tohoto pásu a Lachy sądecké."]),
                ("Podle toho, za koho se lidé mají", [f"{REIN}, s. 244): v Kocierzi a Krzeszowě se hlásili ke Goralům, v Tarnawě Dolné, Mucharzi a Dobré k Lachům. Podle sousedů patřily Rzyki ke Goralům, Targanice a Śleszowice k Lachům.",
                "K. Mátyás (1884, s. 1): obyvatelé Sosnowic si říkali Lachové a za Goraly měli už lidi od Lanckorony a Kalwarie dál do "
                "hor."])]),
            ("Kliščáci a Babohorci", [
                ("Kliščáků 14 vesnic", [f"{POL}, s. 123) je jmenuje a dodává, že se sami nazývají Goraly."]),
                ("Kliščáků 22 vesnic", ["K. Ceklarz a J. Masłowiec (2015, podle M. Raka 2022, s. 84) k nim přidávají osm vesnic, které má Pol u Babohorců."]),
                ("Jméno přijímá jen část obyvatel", ["J. Skałka (2022, s. 171): z 29 dotázaných se ke Kliščákům hlásilo 13, 13 ne a 3 jméno neznali.",
                                                      f"{REIN}, s. 254–255): při výzkumu v terénu jméno Kliščáci neznal nikdo z dotázaných."])]),
            ("Zagórzané a Lachové od Dobré", [
                ("Zagórzané i s Dobrou a Tymbarkem", [f"{POL}, s. 122) k nim počítá 43 vesnic."]),
                ("Zagórzané jen kolem Mszany Dolne", ["Ł. P. Zapała (2017, s. 201) má podle nářečí 15 obcí.",
                                                       "S. Flizak (1956, s. 12–14) jmenuje podle kroje 14 vesnic."]),
                ("Dobra k Lachům", ["Flizak (1956) má Dobrou, Jurków, Półrzeczki, Chyszówki, Wilczyce a Gruszowiec za sousední Lachy.", "Stránka powiatu Limanowa uvádí Lachy od Dobré v jedenácti vesnicích."])]),
            ("Lachové sądečtí", [
                ("Mimo Goraly", [f"{ETNO} a {KAM}, s. 19–20) užívají jméno Lachy Sądeckie."]),
                ("Goralé od Sącze", [f"{POL}, s. 117–118) je popisuje jako Goraly z roviny, Równiaky."])]),
            ("Goralé u Dunajce", [
                ("Dvě skupiny, různá jména",
                 [f"{POL}, s. 116–117) má Goraly od Łącka a od Krościenka a píše, že společné jméno nemají.",
                  f"{ETNO} odlišuje Goraly sądecké a szczawnické; szczawničtí se podle něj dnes spojují s obyvateli obou vesnic Sromowce pod jménem pieninští Goralé."]),
                ("Ochotnica zvlášť, nebo u Łącka", [f"{POL}) ji počítá k Łącku, {ETNO} ji uvádí jako samostatnou skupinu."])])],
        mapy=["**Tato mapa** vyznačuje skupiny po vesnicích podle novějších soupisů; osm vesnic mezi Babohorci a Kliščáky a okolí Rabky, Tymbarku a Jordanowa má jako přechod. Szczyrk má u Goralů, Reinfussův přechodný pás vyznačuje šrafou přechodu."],
        vyrez=(["#Górale babiogórscy", "#Kliszczacy", "#Zagórzanie", "#Lachy od Dobrej", "#Lachy Sądeckie", "#Górale łąccy", "Szczyrk", "Wilkowice", "Stryszów"], 4),
        ku=[(["k:Bieńkówka", "k:Jachówka", "k:Baczyn", "k:Zachełmna", "k:Osielec", "k:Wieprzec", "k:Kojszówka", "k:Żarnówka"],
             "Babohorci (Pol 1851), Kliščáci (2015)"),
            (["k:Dobra|limanowski", "k:Jurków|limanowski", "k:Półrzeczki"], "Zagórzané (Pol 1851), Lachové (Flizak 1956, powiat Limanowa)"),
            (["Tymbark"], "Zagórzané jen u Pola"),
            (["Szczyrk"], "krajní goralská obec (Reinfuss 1946)"),
            (["Wilkowice", "Buczkowice", "Mucharz", "Stryszów", "Słopnice", "k:Łodygowice|żywiecki", "k:Targanice", "k:Ponikiew", "k:Harbutowice"], "přechodný pás (Reinfuss 1946)"),
            (["Podegrodzie"], "středisko Lachů sądeckých"),
            (["Ochotnica Dolna"], "Goralé od Łącka, nebo zvláštní skupina")]),
    dict(
        kod="27_spis_orava_kysuce", cislo="27", nazev="Spiš, Orava a goralské obce na Kysucích",
        uvod="Hranice z let 1920–1924 rozdělila vesnice se stejným nářečím mezi dva státy. Polské práce řadí nářečí k polským, slovenské ho pokládají za pomezní "
             "nebo přechodné. Obě strany přitom vymezují téměř tytéž obce.",
        nazory=[
            ("Nářečí", [
                ("Polské",
                 ["M. Małecki (1938, s. 38–39, 56–57 a 72–73) uvádí na Spiši 46 a na Oravě 23 polských vesnic a k nim čtyři na Kysucích. Psal v době, kdy Polsko část území připojilo."]),
                ("Goralské, pomezní nebo přechodné", ["J. Dudášová-Kriššáková (2016, s. 17–28) vymezuje goralské obce na Spiši, v povodí Popradu a na Oravě, tam 11 na Slovensku a 13 v Polsku."])]),
            ("Kroj na okrajích", [
                ("Oravský i ve vesnicích na Podhalí", ["E. Starek (1966, s. 5 a mapa 2) k oravskému kroji počítá i Załuczne a Odrowąż."]),
                ("Spišský i za Dunajcem", ["E. Starek (1954, s. 10) pokládá za spišský i kroj obou vesnic Sromowce; v Harklowé, Dębnu, Maniowech a Czorsztyně se spišský kroj mísí s novotarským."])]),
            ("Vědomí obyvatel", [
                ("Na polské Spiši", ["I. Kulak (2023, s. 33): 77 % dotázaných se označilo za Poláky, 15 % za Slováky, část jen za Spišany. Podíl Slováků je podle autorky nadsazený, protože přes polovinu rozhovorů vedla se staršími lidmi a ti se za Slováky pokládají častěji."]),
                ("Na polské Oravě", ["R. Kantor (1997, s. 152) odhaduje 60 % Poláků, 30 % jen Oravanů a nejvýš 10 % Slováků."]),
                ("Na slovenské straně",
                 ["B. Sekerášová (2022, s. 53–55): v Novoti a Oravské Polhoře převažuje slovenské vědomí nad goralským, obojí se nevylučuje.",
                  "K. Nowak (2025, s. 9–10): obyvatelé Čadecka se hlásí ke Slovákům."])]),
            ("Slovo „Goralé“", [
                ("Nadřazené odborné jméno", ["Polští odborníci píšou o oravských a spišských Goralech."]),
                ("Označení sousedů", ["Kulak (2023, s. 34): na polské Spiši znamená goral obyvatele Podhalí, místní jsou Spišané."])])],
        mapy=["**Tato mapa** má Oravany a Spišany jako skupiny goralské oblasti po státní hranici; tato hranice není hranicí kroje ani řeči. Załuczne, Odrowąż, Sromowce, Harklowa a Dębno mají šrafu přechodu. Slovenskou stranu popisuje mapa Slovenska."],
        vyrez=(["#Orawiacy", "#Spiszacy", "Nowy Targ", "Zawoja"], 6),
        ku=[(["#Orawiacy"], "polská část Oravy (13 nebo 14 vesnic)"),
            (["#Spiszacy"], "polská část Spiše (14 nebo 15 vesnic)"),
            (["k:Załuczne|nowotarski", "k:Odrowąż|nowotarski"], "oravský kroj (Starek 1966)"),
            (["k:Sromowce Wyżne|nowotarski", "k:Sromowce Niżne|nowotarski"], "spišský kroj (Starek 1954)"),
            (["k:Harklowa|nowotarski", "k:Dębno|nowotarski"], "smíšený kroj (Starek 1954)")]),
    dict(
        kod="28_lemkove_bojkove", cislo="28", nazev="Lemkové, Bojkové a Szlachtowská Rus",
        uvod="Severní hranice Lemků proti Polákům byla poměrně ostrá, proti Bojkům na východě tvořilo hranici široké přechodné pásmo. "
             "Souvislé osídlení zaniklo vysídlením v letech 1944–1947.",
        nazory=[
            ("Severní hranice Lemků", [
                ("Po krajních vesnicích",
                 ["R. Słabczyński (2023, s. 54) jmenuje mimo jiné Wawrzku, Bednarku, Pielgrzymku, Hyrowou a Deszno.",
                  "J. Šemlej (podle J. Tarnovyče 1936) vede hranici nářečí přes Łabowou, Florynku, Bednarku, Hyrowou a Besko.",
                  "Encyclopedia of Ukraine uvádí linii Ptaszkowa – Szymbark – Żmigród – Dukla – Rymanów."]),
                ("Až k Řešovu", ["J. Tarnovyč (1936) popisuje mnohem širší území; Encyclopedia of Ukraine část tohoto rozšíření u Dynowa odmítá."])]),
            ("Východní hranice k Bojkům", [
                ("Přechod mezi Osławou a Solinkou",
                 ["Encyclopedia of Ukraine uvádí přechodný pás mezi Osławou a Solinkou, S. Nabywaniec (1995, s. 85) smíšené obyvatelstvo mezi Osławou a Sanem.",
                  f"{POL}, s. 128–130) má v tomto pásu vesnice na valašském právu jako přechodné."]),
                ("Podle soupisu bojkovských sídel", ["J. Wolski (2016) vyjmenovává 118 sídel západních Bojků."])]),
            ("Čtyři vesnice u Szczawnice", [
                ("Lemkové", ["J. Tyszkiewicz (2024) i J. Tarnovyč (1936) je mají za lemkovské."]),
                ("Blíž spišským Rusínům", [f"{ETNO} píše, že kulturou byly bližší Rusínům na Spiši.",
                                               "R. Reinfuss (1947, s. 160–164) je od Lemkoviny odděluje a popisuje blízké styky s vesnicemi Veľký Lipník, Stráňany, Litmanová a Kamienka."]),
                ("Vlastní jméno Rusnaci", ["Tyszkiewicz (2024, s. 35) uvádí, že si tak obyvatelé říkali a cítili se odlišní."])]),
            ("Vztah k Ukrajincům", [
                ("Samostatní Lemkové, nebo část Ukrajinců", ["B. Halczak popisuje dva spolky založené roku 1989, které hájí opačné výklady."])])],
        mapy=[f"{KAM_MAPA} ukazuje stav roku 2020: Lemky jako drobné ostrůvky a místo Bojků skupinu osadníků.",
              "**Tato mapa** má Lemky, Bojky a Rusíny jako kraj se šrafou, stav do roku 1947; čtyři vesnice u Szczawnice zvlášť."],
        vyrez=(["#Łemkowie", "#Bojkowie", "#Rusini Szlachtowscy"], 5),
        ku=[(["#Rusini Szlachtowscy"], "Lemkové, nebo samostatná rusínská skupina"),
            (["Komańcza", "Cisna"], "přechod Lemků a Bojků"),
            (["k:Bednarka", "k:Pielgrzymka|jasielski"], "krajní lemkovské vesnice na severu"),
            (["Besko"], "krajní bod podle Šemleje"),
            (["Lutowiska"], "Bojkové")]),
    dict(
        kod="29_rusini_krosno_dolinane", cislo="29", nazev="Rusíni od Krosna a Dolinané",
        uvod="Severně od Krosna ležel do roku 1945 ostrůvek rusínských vesnic. V literatuře se jeho obyvatelům říká Zamiešanci. Prameny se neshodují v počtu vesnic "
             "ani ve vztahu k Lemkům. U Dolinanů kolem Sanoku chybí ustálený rozsah.",
        nazory=[
            ("Rusíni od Krosna: jméno", [
                ("Zamiešanci", ["Jméno dali podle sborníku Ruś Krośnieńska (2013, s. 5 a 29) sousední Lemkové, do literatury ho uvedl I. Verchratskyj (s. 36)."]),
                ("Rusíni", ["Tak se nazývali sami; sborník Ruś Krośnieńska (2013, s. 13, 15 a 120) zachycuje i jejich nesouhlas se jménem Zamiešanci."])]),
            ("Rusíni od Krosna: rozsah", [
                ("Deset vesnic", [f"{POL}, s. 129) počítá i Wólku Bratkowskou, sborník z roku 2013 (s. 69) místo ní Jabłonicu."]),
                ("Jedenáct vesnic", ["I. Korostianskyj (sborník z roku 2013, s. 29) přidává k jádru devíti vesnic Jabłonicu a Malinówku."]),
                ("Šestnáct vesnic", ["J. Tarnovyč (1936) přidává další obce na severu."])]),
            ("Vztah k Lemkům", [
                ("Část Lemků", ["J. Tarnovyč (1936) a B. Horbal (2010, podle sborníku z roku 2013, s. 12)."]),
                ("Samostatní", ["J. Czajkowski (podle téhož sborníku, s. 11) i článek na s. 69 je k Lemkům nepočítají."])]),
            ("Dolinané", [
                ("Smíšená skupina u Leska a Sanoku", ["P. Olbert (2016, s. 446) popisuje polsko-rusínskou skupinu s malou německou příměsí."]),
                                                    ("Ukrajinská skupina kolem Sanoku",
                                                     ["M. Łesiów (podle L. Bednarczuka 2017, s. 126) klade ukrajinské Dolinany kolem "
                                                      "Sanoku až po Brzozów a Dynów. Bednarczuk jmenuje ukrajinské vsi i na západ od "
                                                      "Sanu, například Pakoszówku, Jurowce, Srogów, Lalin, Izdebki, Waru a Łubno."]),
                ("Obyvatelé nížiny Sanu", ["M. Hluško (2017, s. 9, podle A. Fischera) užívá jméno pro okolí Přemyšle a Jarosławi."])])],
        mapy=["**Tato mapa** má Rusíny od Krosna po vesnicích se šrafou, stav do roku 1945. Dolinany nevyznačuje, protože chybí ustálený rozsah a úplný výčet obcí; okolí Sanoku je v kraji Ziemia przemyska i sanocka."],
        vyrez=(["#Rusini od Krosna", "Krosno", "Sanok", "Lesko"], 5),
        ku=[(["#Rusini od Krosna"], "rusínské vesnice do roku 1945"),
            (["Sanok", "Lesko"], "okolí Dolinanů (Olbert 2016)")]),
    dict(
        kod="30_rzeszowiaci_lasowiaci", cislo="30", nazev="Rzeszowiaci a Lasowiaci",
        uvod="Obě skupiny vymezili národopisci až ve 20. století. Hranice mezi nimi vede přibližně mezi úrodným pásem u Wisłoku a bývalým sandoměřským pralesem.",
        nazory=[
            ("Rzeszowiaci", [
                ("Tři skupiny podle kroje",
                 ["F. Kotula (1951, s. 9–11) rozlišuje kroj řešovský, łańcucký a przeworský. Na severu vede hranici po Wisłoku a říčce Czarna, na východě mezi Przeworskem a Jarosławí.",
                  "Kotula (1951 a 1955) jmenuje vesnice obou prvních krojů a kolem nich přechodné pásmo; przeworský kroj po vesnicích nevymezuje.",
                  "Přehled krojů strojeludowe.net klade hranici mezi łańcuckým a przeworským krojem mezi vsi Rogóżno a Grząska. Řešovský "
                  "vede na západě po Świlczu, na jihu po Babici a Tyczyn."]),
                ("Osa Řešov – Łańcut – Przeworsk", ["P. Olbert (2016, s. 453) je klade do tohoto pásu."]),
                ("I k Ropczycím a Jarosławi", ["T. Tomaszek (2021, s. 47–49) připomíná autory se širším vymezením a tři podskupiny."]),
                ("Jméno z odborné literatury", ["Podle Tomaszka (s. 48) ho roku 1925 zavedl J. S. Bystroń pro potřeby třídění.",
                                                 "Kotula (1951) píše, že společné vědomí skupina nemá a že jménem Rzeszowiaci lidé rozumějí měšťany z Řešova."])]),
            ("Lasowiaci", [
                ("Mezi Vislou a Sanem", ["Olbert (2016, s. 447) je klade mezi Vislu a San a na část levého břehu Sanu."]),
                                       ("Osmnáct vesnic u Tarnobrzegu",
                                        ["K. Mátyás (1905, s. 1) vypisuje „lasowské“ vsi tarnobrzeského okresu: Mokrzyszów, Ocice, "
                                         "Stale, Cygany, Sobów, Żupawa, Jeziórko, Grębów, Jamnica, Krawce, Alfredówka, Tarnowska Wola, "
                                         "Dęba, Rozalin, Dąbrowica, Chmielów a za Sanem Rzeczyca Długa a Jastkowice."]),
                                       ("Až k Biłgoraji",
                                        ["F. Kotula (1961, podle K. Kowalik 2018, s. 60) vede jejich území na severovýchodě k Zaklikowu, "
                                         "Janowu, Frampolu, Biłgoraji a Krzeszowu.",
                                         "R. Reinfuss (1980, podle téže práce) jmenuje mimo jiné obce Rzeczyca Długa, Brandwica, Pławo, "
                                         "Wierzawice, Majdan Sieniawski, Biłgoraj a Tarnogród.",
                                         "K. Ruszel (1994, tamtéž) má otázku hranic za otevřenou."]),
                ("Vesnice pod vlivem łańcuckého kroje", ["Kotula (1955, s. 11–12) k Lasowiakům počítá Dąbrówki, Białobrzegi, Korniaktów, část Bud Łańcuckých, Medynie a Grodzisko.",
                                                         "Přehled krojů strojeludowe.net má Grodzisko Dolne a Górne za enklávu "
                                                         "łańcuckého kroje."])])],
        mapy=["**Tato mapa** má Rzeszowiaky podle Kotuly, u Przeworska jen podle jeho slovního vymezení; přechodné pásmo je šrafované. Lasowiaky nevyznačuje, protože úplný výčet obcí chybí; prameny uvádějí vsi jen u Tarnobrzegu, jinde hraniční místa. Územím Rzeszowiaků vede hranice Malopolska a kraje Ziemia przemyska i sanocka podle správy 16. století."],
        vyrez=(["#Rzeszowiacy", "Ropczyce", "Jarosław", "Leżajsk", "Tarnobrzeg", "Nisko", "Kolbuszowa"], 6),
        ku=[(["Rzeszów", "Łańcut", "Przeworsk"], "osa Rzeszowiaků"),
            (["Ropczyce", "Jarosław"], "jen v širším pojetí Rzeszowiaků"),
            (["Kolbuszowa", "Nisko", "Tarnobrzeg"], "Lasowiaci"),
            (["k:Świlcza", "k:Tyczyn", "k:Czudec", "k:Zaczernie"], "řešovský kroj (Kotula 1951)"),
            (["k:Markowa", "k:Husów", "k:Krzemienica|łańcucki", "Gać"], "łańcucký kroj (Kotula 1955)"),
            (["k:Bratkowice", "k:Głogów Małopolski", "k:Stobierna|rzeszowski", "k:Pstrągowa", "k:Lecka"], "přechodné pásmo (Kotula 1951)"),
            (["k:Dąbrówki|łańcucki", "k:Białobrzegi|łańcucki"], "Lasowiaci s vlivem łańcuckého kroje (Kotula 1955)"),
            (["Leżajsk", "Sokołów Małopolski"], "pomezí obou skupin")]),
    dict(
        kod="31_pogorzane_krakovane", cislo="31", nazev="Pogórzané a východní Krakované",
        uvod="Jméno Pogórzané je novodobé. Hranici proti Krakovanům na severu udávají prameny jen podle krajiny, západní a východní část dělí stará hranice Polska a Rusi.",
        nazory=[
            ("Pogórzané", [
                ("Západní a východní část",
                 ["P. Olbert (2016, s. 446) klade západní část od Białé po Jasiołku a Wisłok, východní od Wisłoku po střední San.",
                  "Přehled krojů strojeludowe.net má západní odrůdu kroje u Gorlic, Biecze a Bobowé, východní u Dynowa, Krosna a "
                  "Brzozowa."]),
                ("Stará politická hranice", ["S. Nabywaniec (1995, s. 89, podle M. Parczewského) ji pro 11.–14. století vede přes Dukelský průsmyk, Jasiołku a Babici u Řešova."])]),
            ("Hranice s Lachy sądeckými", [
                ("Po pěti vesnicích", ["Portál Etnozagroda ji vede přes obce Jastrzębia, Lipnica Wielka, Korzenna, Posadowa a Cieniawa."])]),
            ("Hranice s Krakovany", [
                ("Jen podle krajiny", ["Severní hranici Pogórzanů popisují prameny jen okolím Tarnowa, Tuchowa, Ryglic, Pilzna a Brzostku."]),
                ("Východní Krakované podle nářečí",
                 ["S. Urbańczyk (podle přehledu nářečí) je klade mezi čáru Jędrzejów – Miechów – Proszowice – Koszyce – Brzesko a čáru Czarna – Połaniec – Tarnów."]),
                ("Východní Krakované podle kroje",
                 ["Přehled krojů strojeludowe.net uvádí střediska Dąbrowa Tarnowska, Pińczów, Proszowice a Brzesko.",
                  "Portál Etnozagroda je na pravém břehu Visly klade až po Tarnów a Wojnicz; obě města starší badatelé počítali k "
                  "západním Krakovanům."])])],
        mapy=["**Tato mapa** Pogórzany ani východní Krakovany nevyznačuje; území je v Malopolsku a východní část v kraji Ziemia przemyska i sanocka."],
        vyrez=([("Tarnów", "Tarnów"), "Tuchów", "Pilzno", "Gorlice", "Jasło", "Krosno", "Brzozów", "Strzyżów"], 6),
        ku=[(["Tuchów", "Ryglice", "Pilzno", "Brzostek"], "pomezí Pogórzanů a Krakovanů"),
            (["Gorlice", "Jasło"], "západní Pogórzané"),
            (["Brzozów"], "východní Pogórzané")]),
]

SU = sporna_uzemi.Sporna(
    MAPA, BODY, jednotka=("obec", "obce", "po obcích"), okresy="powiaty",
    uvod="Polsko nemá jedno uznávané národopisné členění. Mapa má vlastní velké kraje podle historických správních hranic a uvnitř nich skupiny tam, "
         "kde prameny vyjmenovávají obce. Tady jsou místa, kde se prameny rozcházejí, a kdo který názor zastává. Jména obcí jsou polsky; řádek tabulky "
         "je gmina, u dělených gmin vesnice.",
    tiraz="Podkladová data: GUGiK, 2026 (PRG a BDOO; upraveno: výběr, spojení, zjednodušení); "
          "řeky za hranicí: OpenStreetMap, licence ODbL, openstreetmap.org/copyright",
    popis_1945="stav do let 1945–1947, pak se obyvatelstvo z velké části vyměnilo")

if __name__ == "__main__":
    SU.hlavni(sys.argv[1:])
