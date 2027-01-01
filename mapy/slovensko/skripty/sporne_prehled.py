#!/usr/bin/env python3
"""Sporná území Slovenska: texty (názory pramenů a doklady), detailní mapy a sporne_body/PREHLED.md.

Formát seznamu BODY a pravidla pro texty popisuje skripty/sporna_uzemi.py. Podrobné prameny jsou v pomezi.md a srovnani.md.
Z publikace Kultúrne regióny Slovenska (2025) smí být v tabulkách jen zařazení jmenovaných katastrů, úplný soupis obcí do gitu nepatří.

Spuštění z kořene projektu:  .venv/bin/python -I mapy/slovensko/skripty/sporne_prehled.py [kód území ...]
Bez kódu nakreslí detaily všech území do sporne_body/mapy/; přehled se zapíše vždy.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3] / "skripty"))
import katalog
import sporna_uzemi

MAPA = katalog.mapa_skriptu(__file__)
KNIHA = "Kniha *Kulinárna kultúra regiónov Slovenska* (2012"
DNES = "*Kultúrne regióny Slovenska* (2025)"

BODY = [
    dict(
        kod="01_zahorie_malokarpatsko", cislo="1", nazev="Malokarpatsko, Záhorie a Bratislava",
        podklady=[("pomezi.md", "Malé Karpaty, Záhorie a okraj Bratislavy")],
        uvod="Vinařské obce pod Malými Karpaty tvoří pás od Bratislavy k severovýchodu. Prameny se liší v tom, kde tento pás končí, zda jsou "
             "součástí Malokarpatska i bratislavské čtvrti a kam patří poutní Marianka.",
        nazory=[("Bratislava a její čtvrti", [
            ("K Malokarpatsku",
             [f"{KNIHA}, s. 149) vede region od Devínské Nové Vsi přes Bratislavu s Dúbravkou, Račou a Vajnory po Dolné a Horné Orešany."]),
            ("Samostatný region",
             [f"{DNES} vyčleňují Bratislavu jako vlastní kulturní region."]),
            ("Okrajové části k Záhorí",
             ["Tatáž kniha z roku 2012 (s. 382) píše, že Záhorie zasahuje až na okraj Bratislavy, a jmenuje Záhorskou Bystricu; "
              "na s. 395 řadí k vinařským obcím Záhorí i Devínskou Novou Ves, Lamač, Devín a Dúbravku.",
              "Malacký kroj (portál Záhorí.sk) zahrnuje Marianku, Záhorskou Bystricu, Devínskou Novou Ves, Dúbravku, Lamač i Devín.",
              "S. Pápay (Bratislavská župa, 1904, s. 234) píše, že se kroj malackého okresu, hlavně jeho horní části, od kroje zbytku "
              "župy v mnohém liší."])]),
            ("Severní konec (Smolenice, Lošonec)", [
                ("K Trnavsku",
                 ["Kniha z roku 2012 končí Malokarpatsko u Horných Orešan a Smolenice s Lošoncem jmenuje v kapitole o Trnavsku (s. 342–343). "
                  "Osadu Smolenice-Jahodník ale uvádí i u Malokarpatska (s. 150).",
                  "Vlastivedný slovník obcí na Slovensku má trnavský kroj i v Horných Orešanech."]),
                ("K Malokarpatsku", [f"Tak je řadí {DNES}."])]),
            ("Marianka", [
                ("K Záhorí",
                 ["Kniha z roku 2012 (s. 383) ji jmenuje mezi poutními místy Záhorí a stejně ji uvádí Bratislavský kraj."]),
                ("K Bratislavě", [f"Tak ji řadí {DNES}."])])],
        mapy=["**M. Benža (Kontexty 2/2011)** shrnuje starší členění; většina z nich vychází z hranic bývalých žup, Záhorie, Kysuce, Horehronie a Zamagurie ale vznikly mimo ně."],
        vyrez=(["Marianka", "k:Rača", "k:Smolenice", "k:Horné Orešany", "k:Vajnory", "k:Devínska Nová Ves"], 5),
        ku=[(["k:Devínska Nová Ves", "k:Dúbravka|Bratislava IV", "k:Rača", "k:Vajnory"], "jmenované u Malokarpatska (2012)"),
            (["k:Dolné Orešany"], "severní konec Malokarpatska (2012)"),
            (["k:Horné Orešany"], "severní konec Malokarpatska (2012); trnavský kroj (Vlastivedný slovník obcí)"),
            (["k:Smolenice", "k:Lošonec"], "dál na severovýchod než Orešany"),
            (["k:Marianka"], "poutní místo Záhorí (2012)"),
            (["k:Záhorská Bystrica"], "jmenovaná u Záhorí (2012)")]),
    dict(
        kod="02_trnavsko_zitny_ostrov", cislo="2", nazev="Trnavsko a Žitný ostrov",
        podklady=[("pomezi.md", "Žitný ostrov a Trnavsko")],
        uvod="Žitný ostrov mezi Dunajem a Malým Dunajem má převážně maďarské obyvatelstvo. Slovenské prameny ho buď připojují k Trnavsku, "
             "nebo ho popisují samostatně, a maďarské v něm ještě odlišují jižní Csilizköz. Na severovýchodě Trnavska není jednotné zařazení Hlohovce.",
        nazory=[("", [
            ("Trnavsko zasahuje i na Žitný ostrov",
             [f"{KNIHA}, s. 341) to píše v popisu Trnavska, rozsah po obcích neuvádí. Jmenuje "
              "německé osídlení od Bratislavy po Kvetoslavov (s. 341) a okres Dunajská Streda (s. 342)."]),
            ("Okolí Komárna u Nitrianska",
             ["Tatáž kniha ho popisuje v kapitole o Nitriansku (s. 193 a 197–198)."]),
            ("Žitný ostrov jako samostatný region",
             [f"{DNES} ho mají jako vlastní region.",
              "Maďarský národopisný lexikon (heslo Csallóköz) ho vymezuje mezi Dunajem a Malým Dunajem od Bratislavy ke Komárnu.",
              "E. Pápay (Komárenská župa, 1907, s. 165) odlišuje Žitný ostrov od okresu Dvory nad Žitavou, kam patřilo i Hurbanovo."]),
            ("Horní a dolní ostrov",
             ["Studie ve sborníku Slovenského národního muzea (2001, s. 111) popisuje předválečné rozlišení západní části v Bratislavské župě "
              "a východní v Komárenské.",
              "S. Pápay (1904, s. 229 a 232) rozlišuje horní a dolní ostrov i uvnitř Bratislavské župy."])]),
            ("Csilizköz", [
                ("Zvláštní část ostrova",
                 ["J. Liszka (heslo Csilizköz) jmenuje sedm vsí mezi Dunajem a říčkou Čiliž, které obchodovaly s Győrem a Komárnem.",
                  "Je to týchž sedm obcí, které při sčítání 1910 patřily k Rábské župě (Győr).",
                  "J. Liszka (1992, s. 15) má národopisnou svébytnost Csilizközu za dosud otevřenou otázku."])]),
            ("Hlohovec", [
                ("K Nitriansku", ["Roku 1910 byl v Nitranské župě (J. Majo, s. 792)."]),
                ("K Trnavsku",
                 ["Pátková (Slovenský národopis 1954, s. 94) počítá k trnavskému kroji některé obce hlohovského okresu; město samo nejmenuje."]),
                ("K dolnímu Považí",
                 ["Publikace Tradícia v slove (s. 112) klade na dolní Považí kraj od Hlohovce po Šurany.", f"Stejně ho řadí {DNES}."])])],
        mapy=["**Mapa podle členění z roku 2025** má Žitný ostrov samostatně; všech jeho 152 katastrů leží na mapě tradičních regionů v Trnavsku."],
        vyrez=(["k:Kvetoslavov", "k:Dunajská Streda", "k:Komárno", "k:Medveďov", "k:Trnava", "k:Hlohovec"], 6),
        ku=[(["k:Kvetoslavov"], "německé osídlení západu ostrova (2012)"),
            (["k:Dunajská Streda", "k:Komárno"], "Žitný ostrov podle maďarského lexikonu"),
            (["k:Baloň", "k:Čiližská Radvaň", "k:Kľúčovec", "k:Medveďov", "k:Ňárad", "k:Pataš", "k:Sap"], "Csilizköz; roku 1910 Rábská župa (Győr)"),
            (["k:Hlohovec"], "roku 1910 Nitranská župa; dolní Považie (Tradícia v slove, 2025)")]),
    dict(
        kod="03_piestansko", cislo="3", nazev="Piešťansko",
        podklady=[("pomezi.md", "Piešťanský kroj na obou stranách hranice Trnavska a Trenčianska")],
        uvod="Piešťanský kroj se nosil po obou stranách rozhraní Trnavska a Trenčianska. Prameny se liší v tom, "
             "jestli jeho území dělí, nebo nechávají pohromadě.",
        nazory=[("", [
            ("Piešťany s okolím k trnavské oblasti",
             ["Kniha Kroj ako inšpirácia (s. 26) řadí podle J. Podoláka (1957) a M. Benži piešťanský kroj do trnavské oblasti tradiční kultury. Podle výstavy Od Váhu do sveta a späť "
              "mu připisuje 26 obcí v šesti skupinách, na severu až po Hôrku nad Váhom."]),
            ("Hranice uvnitř území kroje",
             [f"{KNIHA}) vymezuje Trnavsko pahorkatinou po výběžek Považského Inovce (s. 341) a k Trenčiansku řadí Pováží s Čachtickým hradem "
              "(s. 316). Na mapě tradičních regionů tak deset z 26 obcí leží v Trnavsku a šestnáct v Trenčiansku."]),
            ("Celé ke Strednému Považí",
             [f"Všech 26 obcí tam řadí {DNES}."]),
           ("Rozdíly uvnitř kroje",
            ["J. Sziklay (Nitranská župa, kolem 1900, s. 209) popisuje jiné zástěry v Brunovcích a Potvoricích, vyšívané žlutě, a jiné v "
             "Krakovanech a Trebaticích, kde se nosila jen černá, zelená nebo modrá."])]),
            ("Hrachovište", [
                ("Dva kroje v jedné obci",
                 ["Obecní kronika popisuje katolický kroj blízký piešťanskému a evangelický blízký myjavskému."])])],
        mapy=["**Mapa podle členění z roku 2025** vede hranici Stredného Považí až za Piešťany, tedy jižněji než mapa tradičních regionů."],
        vyrez=(["k:Piešťany", "k:Podolie", "k:Hrachovište", "k:Hôrka nad Váhom", "k:Veľké Orvište", "k:Banka"], 5),
        ku=[(["k:Piešťany", "k:Banka", "k:Moravany nad Váhom", "k:Hubina", "k:Ducové"], "skupina 1a piešťanského kroje"),
            (["k:Modrová", "k:Modrovka", "k:Stará Lehota", "k:Nová Lehota|Nové Mesto nad Váhom", "k:Lúka", "k:Hrádok", "k:Hôrka nad Váhom"], "skupina 1b"),
            (["k:Nová Ves nad Váhom"], "skupina 1c"),
            (["k:Krakovany", "k:Trebatice", "k:Ostrov|Piešťany", "k:Veľké Orvište", "k:Očkov"], "skupina 2a"),
            (["k:Bašovce", "k:Horná Streda", "k:Podolie", "k:Pobedim", "k:Častkovce"], "skupina 2b"),
            (["k:Brunovce", "k:Považany", "k:Potvorice"], "skupina 2c"),
            (["k:Hrachovište"], "katolický kroj blízký piešťanskému, evangelický myjavskému")]),
    dict(
        kod="04_myjavsko_povazie", cislo="4", nazev="Myjavsko a Pováží",
        podklady=[("pomezi.md", "Myjavsko a Pováží")],
        uvod="Myjavské kopanice leží mezi Záhorím a Pováží. Rozhraní u Staré Turé a Bzinců se v pramenech řídí jednou správou, jindy osídlením "
             "a krojem.",
        nazory=[("Stará Turá, Lubina a Bzince pod Javorinou", [
            ("K Myjavsku",
             [f"{KNIHA}, s. 175) uvádí u Myjavska Starou Turou a na s. 176 staroturanské a lubinské kopanice.",
              "Monografie Bzinců (s. 70–71) popisuje kopanice obyvatel Hrušového, které zasahovaly i do Bzinců a Vaďovců.",
              f"{DNES} řadí všechny k regionu Kopanice."]),
            ("K Novému Mestu nad Váhom",
             ["Při sčítání 1910 patřily k tamnímu okresu (J. Majo, s. 802–803); Hrubá Strana, dnes část Bzinců, patřila k Moravskému Lieskovému "
              "v Trenčínské župě.",
              "Katalog krojů řadí lubinský kroj s Bzincemi k Považí."])]),
            ("Hrachovište a Vaďovce", [
                ("Dva směry podle vyznání nebo podle doby",
                 ["V Hrachovišti se podle obecní kroniky nosil katolický kroj podobný piešťanskému a evangelický podobný myjavskému.",
                  "Ve Vaďovcích se starší kroj podobal myjavskému, mladé ženy začaly na začátku 20. století nosit lubinský (historie obce)."])]),
            ("Čachtice a Višňové", [
                ("K Pováží",
                 ["Kniha z roku 2012 (s. 316) jmenuje Čachtický hrad v kapitole o Trenčiansku. Višňové přitom roku 1910 patřilo k okresu Myjava stejně "
                  "jako Hrachovište a Vaďovce."])]),
            ("Bošáca a Horná Súča", [
                ("K myjavským kopanicím", ["Kniha z roku 2012 (s. 175) popisuje kopanice od Senice až k údolí Vláry."]),
                ("K Trenčiansku", [f"Tatáž kniha (s. 316) je uvádí i u Trenčianska a {DNES} u Stredného Považí."])]),
            ("Hranice se Záhorím", [
                ("Přibližná čára Jablonica – Prietrž – Turá Lúka – Vrbovce",
                 ["Uvádějí ji shodně kapitoly o Myjavsku i o Záhorí (2012, s. 175 a 382)."])])],
        mapy=["**Obě mapy** se tu shodují, liší se jen jména: Myjavsko a Kopanice, Trenčiansko a Stredné Považie."],
        vyrez=(["k:Myjava", "k:Vrbovce", "k:Moravské Lieskové", "k:Čachtice", "k:Jablonica", "k:Bošáca", "k:Horná Súča"], 4),
        ku=[(["k:Stará Turá"], "Myjavsko (2012); roku 1910 okres Nové Mesto nad Váhom"),
            (["k:Lubina", "k:Dolné Bzince", "k:Horné Bzince", "k:Hrušové"], "roku 1910 okres Nové Mesto nad Váhom"),
            (["k:Hrubá Strana"], "dříve část Moravského Lieskového, Trenčínská župa"),
            (["k:Hrachovište"], "roku 1910 okres Myjava; dva kroje podle vyznání"),
            (["k:Vaďovce"], "roku 1910 okres Myjava; kroj myjavský, později lubinský"),
            (["k:Višňové|Nové Mesto nad Váhom"], "roku 1910 okres Myjava"),
            (["k:Čachtice", "k:Moravské Lieskové"], "Pováží"),
            (["k:Bošáca", "k:Horná Súča"], "kopanice (2012, s. 175) i Trenčiansko (s. 316)"),
            (["k:Jablonica", "k:Prietrž", "k:Turá Lúka", "k:Vrbovce"], "přibližná hranice Myjavska a Záhorí (2012)")]),
    dict(
        kod="05_povazie_kysuce", cislo="5", nazev="Trenčiansko, Žilinsko, Kysuce a Pováží",
        podklady=[("srovnani.md", "celý")],
        uvod="Údolí středního a horního Váhu patřilo k jedné velké Trenčínské župě. Prameny ho dělí buď podle ní, nebo podle řek a měst.",
        nazory=[("", [
            ("Trenčiansko a vedle něj Žilinsko s Kysucemi",
             [f"{KNIHA}, s. 316) popisuje Trenčiansko podél středního Váhu od Bílých Karpat a Javorníků po Považský Inovec a Strážovské vrchy. Žilinské kotlině "
              "a Kysucím věnuje společnou kapitolu (s. 443).",
              "Také T. Mrázek a kol. (2018, s. 37) spojují Kysuce s okolím Žiliny a Bytče, i když by se podle nich daly popsat zvlášť."]),
            ("Stredné Považie, Horné Považie a Kysuce",
             [f"{DNES} dělí Pováží na střední a horní. Bytča a Žilina patří k hornímu, Kysuce jsou zvlášť."])]),
            ("Bánovce nad Bebravou", [
                ("K Trenčiansku",
                 ["Roku 1910 patřily do Trenčínské župy (Majo, s. 838), podle které se na mapě tradičních regionů řadí okrajové obce.",
                  "Kniha z roku 2012 (s. 317) je jmenuje mezi řemeslnými středisky středního Pováží.",
                  "A. V. Šembera (1864, s. 69) počítá nářečí Bánovců k dolnotrenčianskému."]),
                ("K Ponitří",
                 [f"{DNES} je řadí ke Strednému Ponitrí; členění se opírá i o povodí a Bebrava teče do Nitry."])])],
        mapy=["**Starší členění podle M. Benži (Kontexty 2/2011):** většina vychází z hranic bývalých žup, Kysuce ale podle něj vznikly mimo ně."],
        vyrez=(["k:Trenčín", "k:Bánovce nad Bebravou", "k:Čadca", "k:Žilina", "k:Veľká Bytča", "k:Kysucké Nové Mesto"], 8),
        ku=[(["k:Trenčín"], "střed Trenčianska"),
            (["k:Veľká Bytča"], "tradičně Trenčiansko, dnes Horné Považie"),
            (["k:Žilina", "k:Kysucké Nové Mesto", "k:Čadca"], "společná kapitola Žilinsko a Kysuce (2012)"),
            (["k:Bánovce nad Bebravou"], "roku 1910 Trenčínská župa, dnes Stredné Ponitrie")]),
    dict(
        kod="06_tekov_ponitrie", cislo="6", nazev="Tekov a Ponitří",
        podklady=[("pomezi.md", "Tekov a Ponitří")],
        uvod="Na rozhraní Tekova a Nitrianska vedla hranice dvou stolic. Podle ní dělí kraj starší prameny. Dnešní členění "
             "vychází z regionální identity a z přírodních podmínek, mimo jiné z povodí.",
        nazory=[("Oslany a okolí", [
            ("K Tekovu",
             [f"{KNIHA}, s. 294) jmenuje Oslany v kapitole o Tekově jako středisko řemesel.",
              "Roku 1910 byly Oslany sídlem okresu v Tekovské župě (J. Majo, s. 835).",
              "Popis lidu Tekovské župy (1903, s. 158–159) jmenuje Oslany mezi obcemi s vyšívanou vestou a kroj Brodzan uvádí jako "
              "zvláštní."]),
            ("K Ponitří",
             [f"{DNES} řadí část obcí někdejšího okresu k Horné Nitře a část ke Strednému Ponitrí."])]),
            ("Kostoľany pod Tribečom", [
                ("Hranice stolic uvnitř obce",
                 ["Podle obecního dokumentu (s. 10) vedla potokem Drevenica: levý břeh s kostelem sv. Jiří patřil k Tekovu, pravý s hradem Gýmeš k Nitranské stolici. Platilo to do 19. století, "
                  "části se spojily roku 1873."]),
                ("K Nitriansku",
                 ["Roku 1910 má obec jediný záznam v Nitranské župě (Majo, s. 795) a kniha z roku 2012 ji zmiňuje v kapitole o Nitriansku (s. 192 a 197)."]),
                ("K Tekovu", [f"Tak ji řadí {DNES}."])]),
            ("Partizánske", [
                ("Různá minulost částí města",
                 ["Malé a Veľké Bielice byly roku 1910 v Nitranské župě (Majo, s. 797). Šimonovany, "
                  "další z obcí, ze kterých město vzniklo, patřily k okresu Oslany v Tekovské župě (s. 835)."])])],
        mapy=["**Mapa podle členění z roku 2025** má Tekov na západě menší o dvě oddělené části, okolí Vrábel (18 katastrů) a okolí Oslan "
              "(16 katastrů). Kostoľany pod Tribečom naopak řadí k Tekovu."],
        vyrez=(["k:Oslany", "k:Kostoľany pod Tribečom", "k:Veľké Uherce", "k:Kamenec pod Vtáčnikom", "k:Malé Bielice", "k:Vráble"], 5),
        ku=[(["k:Oslany", "k:Bystričany", "k:Čereňany", "k:Zemianske Kostoľany", "k:Horná Ves|Prievidza", "k:Kamenec pod Vtáčnikom"],
             "roku 1910 okres Oslany v Tekovské župě"),
            (["k:Brodzany", "k:Kolačno", "k:Malé Uherce", "k:Veľké Uherce", "k:Pažiť", "k:Veľké Kršteňany"], "roku 1910 okres Oslany v Tekovské župě"),
            (["k:Kostoľany pod Tribečom"], "hranice stolic přímo v obci"),
            (["k:Malé Bielice", "k:Veľké Bielice"], "roku 1910 Nitranská župa"),
            (["k:Vráble"], "tradičně Tekov, dnes Dolná Nitra")]),
    dict(
        kod="07_dolny_hron", cislo="7", nazev="Dolní Hron, Hont a Podunajsko",
        podklady=[("pomezi.md", "Dolní Hron, Hont a někdejší Ostřihomská župa")],
        uvod="Kraj u ústí Hronu a Ipľa patřil ke třem župám. Tradiční členění nemá pro obce někdejší Ostřihomské župy vlastní region, dnešní tu vyčleňuje Podunajsko.",
        nazory=[("Obce Ostřihomské župy (Štúrovo a okolí)", [
            ("K Nitriansku a Tekovu",
             [f"{KNIHA}, s. 192) vymezuje Nitriansko na západě a jihu Váhem a státní hranicí, na východě ale bývalou Nitranskou župou. "
              "O Tekovu píše, že ho od státní hranice dělí jen úzký pás (s. 293). Obce Ostřihomské župy výslovně nezařazuje.",
              "Farná, Keť, Kuraľany a Veľké Ludince se na obou mapách řadí k Tekovu."]),
            ("K Podunajsku", [f"Tak většinu z nich řadí {DNES}."]),
          ("Zvláštní část Ostřihomské župy",
           ["Zs. Móricz (Ostřihomská župa, kolem 1910, s. 76) píše, že se severní okres župy od jižního liší i národopisně."])]),
            ("Bajtava, Chľaba, Salka a okolí", [
                ("K Hontu", ["Roku 1910 patřily k okresům Szob a Vámosmikola v Hontské župě (J. Majo, s. 783).",
                             "M. Komoróczy (Hontská župa, 1906, s. 128–129) má Kamenicu nad Hronom a Salku mezi maďarskými obcemi Hontu, "
                             "které patří k Palócům."]),
                ("K Podunajsku", [f"Tak je řadí {DNES}."])]),
            ("Podle kroje", [
                ("Oblast krátkých sukní na dolním Hronu",
                 ["Program obce Bruty (s. 8) k ní počítá Pavlovou a Sikeničku z Hontu i Bruty, Bíňu, Kamenný Most a Kamenín z Ostřihomské župy.",
                  "Maďarský národopisný lexikon (heslo bényi viselet) popisuje kroj týchž šesti vsí. Obce tvořily i sňatkovou skupinu."])])],
        mapy=["**Mapa podle členění z roku 2025** spojuje obě strany Hronu do Podunajska."],
        vyrez=(["k:Štúrovo", "k:Salka", "k:Pavlová", "k:Bruty", "k:Farná|Levice", "k:Veľké Ludince"], 5),
        ku=[(["k:Bajtava", "k:Chľaba", "k:Kamenica nad Hronom", "k:Leľa", "k:Salka", "k:Malé Kosihy"], "roku 1910 Hontská župa"),
            (["k:Pavlová", "k:Sikenička"], "roku 1910 Hontská župa; oblast krátkých sukní"),
            (["k:Bruty", "k:Bíňa", "k:Kamenný Most", "k:Kamenín"], "roku 1910 Ostřihomská župa; oblast krátkých sukní"),
            (["k:Štúrovo"], "roku 1910 Ostřihomská župa"),
            (["k:Farná|Levice", "k:Keť", "k:Kuraľany", "k:Veľké Ludince"], "roku 1910 Ostřihomská župa; na obou mapách Tekov")]),
    dict(
        kod="08_hont_novohrad", cislo="8", nazev="Hont a Novohrad",
        podklady=[("pomezi.md", "Hont a Novohrad")],
        uvod="U Veľkého Krtíša se stýkal Hont s Novohradem. Kroj, jaký se nosil v Plachtincích a Príbelcích, zasahoval přes župní hranici.",
        nazory=[("", [
            ("Podle kroje i přes hranici",
             ["V. Nosáľová (Slovenský národopis 1974, s. 247) vymezuje devátou variantu hontského kroje v Plachtincích, Príbelcích a Záhorcích, ale i v Obeckově "
              "a Sklabiné, které patřily k Novohradu."]),
            ("Podle žup",
             ["Při sčítání 1910 patřily Záhorce do Hontské župy (J. Majo, s. 780), Obeckov a Sklabiná do Novohradské (s. 804)."])]),
            ("Plachtince a Veľká Čalomija", [
                ("K Hontu",
                 ["U Plachtinců to dokládá kroj (Nosáľová) i župa, u Veľké Čalomije župa podle obecních dějin.",
                 "Kniha z roku 2012 (s. 68) uvádí v kapitole o Hontu místní název strapaček z Plachtinců."]),
                ("Spojované s Novohradem",
                 [f"{KNIHA}, s. 235) má výzkum z Horných a Stredných Plachtinců a z „Veľké Čolomije“ v literatuře ke kapitole o Novohradu.",
                 "E. Jóna (2009, s. 73) má nářečí Plachtinců v modrokamenské skupině novohradských nářečí."])]),
            ("Záhorce", [
                ("K Hontu", ["Župa i kroj, viz výše.", "Historie Selešťan, dnes části obce, popisuje polohu na styku obou regionů a příslušnost k Hontské stolici."]),
                ("K Novohradu", [f"Tak je řadí {DNES}."])]),
            ("Opatovská Nová Ves", [
                ("K Hontu", ["Roku 1910 patřila k Hontské župě (J. Majo, s. 780).", f"K Hontu ji řadí i {DNES}."]),
                ("K Novohradu", ["E. Jóna (Novohradské nárečia, 2009, s. 73) má její nářečí mezi novohradskými; příslušnost k Hontské stolici připomíná (s. 18)."])])],
        mapy=["**Mapa podle členění z roku 2025** se na tomto rozhraní liší od tradiční jen u Záhorců."],
        vyrez=(["k:Dolné Plachtince", "k:Dolné Príbelce", "k:Záhorce", "k:Obeckov", "k:Sklabiná", "k:Veľká Čalomija", "k:Opatovská Nová Ves"], 4),
        ku=[(["k:Dolné Plachtince", "k:Horné Plachtince", "k:Stredné Plachtince", "k:Dolné Príbelce", "k:Horné Príbelce"], "hontský kroj, varianta IX"),
            (["k:Záhorce"], "hontský kroj, varianta IX; roku 1910 Hontská župa"),
            (["k:Obeckov", "k:Sklabiná|Veľký Krtíš"], "hontský kroj, varianta IX; roku 1910 Novohradská župa"),
            (["k:Veľká Čalomija"], "Hontská stolice; v literatuře i u Novohradu"),
            (["k:Opatovská Nová Ves"], "roku 1910 Hontská župa; novohradské nářečí (Jóna)")]),
    dict(
        kod="09_hont_tekov_zvolen", cislo="9", nazev="Hont, Tekov a Pliešovce",
        podklady=[("pomezi.md", "Pomezí Hontu s Tekovem a Zvolenskem")],
        uvod="U Banské Štiavnice a Pliešovců se setkávaly tři stolice. Prameny vycházejí z župní hranice, z podobnosti oděvu nebo z dnešních vazeb a docházejí k různým výsledkům.",
        nazory=[("Pliešovce, Sása, Babiná, Bzovská Lehôtka a Zaježová", [
            ("Ke Zvolensku", ["Roku 1910 patřily k okresu Zvolen (J. Majo, s. 868–869). Osamostatnění Zaježové bylo schváleno v prosinci 1958."]),
            ("K Hontu", [f"Tak je řadí {DNES}."]),
            ("Podle oděvu spolu s Dobrou Nivou",
             ["Popis výšivky z Pliešovců v soukromé sbírce uvádí první čtyři vsi mezi obcemi s podobným oděvem a přidává Dobrou Nivu, kterou dnešní členění "
              "nechává ve Stredném Pohroní."]),
            ("Okraj Podpoľaní",
             ["Z. Beňušková a V. Kotradyová (2023, s. 8, pozn. 5) uvádějí Dobrou Nivu, Babinou, Pliešovce a Sásu mezi okrajovými obcemi "
              "Podpoľaní."])]),
            ("Podhorie (Teplá a Žakýl)", [
                ("K Tekovu", ["Roku 1910 byly obě vsi v Tekovské župě (Majo, s. 833).",
                              "V. Nosáľová (Slovenský národopis 1974, s. 225) píše, že Teplá a Žakýl už do Hontu nepatří."]),
                ("K Hontu", [f"Tak je řadí {DNES}.", "Územní plán obce (s. 16) popisuje polohu na hranici stolic a společného rychtáře v roce 1509."])])],
        mapy=["**Mapa podle členění z roku 2025** posouvá Hont na sever proti tradiční mapě právě o těchto sedm katastrů."],
        vyrez=(["k:Pliešovce", "k:Teplá|Banská Štiavnica", "k:Žakýl", "k:Dobrá Niva", "k:Zaježová"], 6),
        ku=[(["k:Pliešovce", "k:Sása|Zvolen", "k:Babiná", "k:Bzovská Lehôtka"], "roku 1910 okres Zvolen; podobný oděv"),
            (["k:Zaježová"], "osamostatnění schváleno v prosinci 1958"),
            (["k:Dobrá Niva"], "oděv podobný jako v Pliešovcích"),
            (["k:Teplá|Banská Štiavnica", "k:Žakýl"], "roku 1910 Tekovská župa")]),
    dict(
        kod="10_zvolensko_podpolanie", cislo="10", nazev="Zvolensko, Podpoľanie a Stredné Pohronie",
        podklady=[("pomezi.md", "Novohrad od Fiľakova po Podpoľanie"), ("srovnani.md", "celý")],
        uvod="Bývalá Zvolenská župa spojovala hornickou Banskou Bystrici s pastýřskou Detvou. Prameny se liší v tom, zda jde o jeden kraj, nebo o dva.",
        nazory=[("", [
            ("Jeden region Zvolensko",
             [f"{KNIHA}, s. 422–423) ho vymezuje územím župy. Podpoľanie popisuje jako jeho jihovýchodní část s vlastním uměním, hudbou a tancem."]),
            ("Podpoľanie a Stredné Pohronie zvlášť",
             [f"{DNES} mají Podpoľanie s Detvou samostatně. Zvolen a Banskou Bystrici spojují se severem Tekova do Stredného Pohroní."]),
           ("Užší a širší Podpoľanie",
            ["Z. Beňušková a V. Kotradyová (2023, s. 7–8): Podpoľanie zabírá většinu bývalé Zvolenské župy, v užším smyslu jen lazovou "
             "oblast. Pro kraj severně od Banské Bystrice se to jméno neužívá, kvůli společným znakům se ale někdy mluví o širším "
             "Podpoľaní.",
             "M. Lukáč Kinčeš (Slovenský národopis 2024, s. 274–275) s tím u obcí ve Starohorských vrších souhlasí jen zčásti. Byly "
             "hornické a vázané na Banskou Bystrici, Podpoľanie bylo zemědělské."])]),
            ("Podkriváň a Stará Huta", [
                ("K Novohradu",
                 ["Studie o stravě Podpoľaní (s. 10) jmenuje Starou Hutu a Trhanovou (dnes část Podkriváně) jako historické výjimky, které patřily k Novohradu.",
                  "Roku 1910 byly v Novohradské župě (J. Majo, s. 805–806)."]),
                ("K Podpoľaní",
                 [f"Tak je řadí {DNES}.", "Tatáž studie popisuje, že lazové osídlení z Detvy sahalo až sem.",
                  "Nářečí Podkriváně se podle E. Jóny (2009, s. 64) od Novohradu odlišuje a shoduje se se Zvolenem a Detvou."])]),
            ("Horný Tisovník", [
                ("K Novohradu", ["Studie o Podpoľaní ho uvádí mezi týmiž výjimkami; k Novohradu ho řadí i dnešní členění.",
                                 "K Novohradu počítá Horný Tisovník i E. Jóna (2009, s. 64–65)."])])],
        mapy=["**Mapa podle členění z roku 2025** nemá Zvolensko vůbec; jeho území dělí mezi Stredné Pohronie a Podpoľanie, okrajově i Hont."],
        vyrez=(["k:Banská Bystrica", "k:Zvolen", "k:Detva", "k:Podkriváň", "k:Stará Huta", "k:Horný Tisovník"], 6),
        ku=[(["k:Zvolen", "k:Banská Bystrica"], "střediska Zvolenska (2012)"),
            (["k:Detva"], "střed Podpoľaní"),
            (["k:Podkriváň", "k:Stará Huta"], "roku 1910 Novohradská župa; lazy osídlené z Detvy"),
            (["k:Horný Tisovník"], "historicky Novohrad")]),
    dict(
        kod="11_gemer_novohrad", cislo="11", nazev="Gemer, Malohont a východ Novohradu",
        podklady=[("pomezi.md", "Gemer, Spiš a Turniansko; Novohrad od Fiľakova po Podpoľanie")],
        uvod="Gemer byl velká župa, ke které se v roce 1803 připojil Malohont. Prameny se liší v tom, zda Malohont popisovat zvlášť, "
             "a kudy vést hranici s Novohradem u Fiľakova.",
        nazory=[("Malohont (Rimavská Sobota a okolí)", [
            ("Západní část Gemera",
             [f"{KNIHA}, s. 46) ho popisuje uvnitř Gemera a připomíná, že původně patřil k Hontské župě."]),
            ("Samostatný region",
             [f"{DNES} ho vyčleňují i s Rimavskou Sobotou.",
              "Místní akční skupina (MAS) Malohont má jiný rozsah, patří k němu například i Drienčany a Teplý Vrch."])]),
            ("Obce mezi Fiľakovem a Rimavskou Sečí", [
                ("Ke Gemeru", ["Belina, Čamovce, Nová Bašta, Šíd, Šurice a Tachty byly roku 1910 v gemerském okrese Rimavská Seč (J. Majo, s. 773–774).",
                                "Program rozvoje Nové Bašty (s. 3) počítá obec k plánovacímu území Gemeru.",
                                "A. Kiss v popisu Gemersko-malohontské župy (red. J. Hunfalvy, 1867; podle A. Paládiho-Kovácse, 1982, s. "
                                "7) uvádí na jejím jihozápadě Palóce v Šuricích, Gemerském Jablonci, Petrovcích, Dubně a Bašte."]),
                ("K Novohradu",
                 [f"Tak je řadí {DNES}."]),
               ("Jedna oblast přes župní hranici",
                ["Maďarský národopisný lexikon (heslo Medvesalja) klade tento kraj do Novohradu i Gemeru. L. Cs. Nagy (2006) jmenuje v "
                 "Medvesalji a okolí mimo jiné Starou a Novou Baštu, Tachty, Studenou, Večelkov, Hajnáčku a Šurice.",
                 "A. Paládi-Kovács (1982, s. 12, mapa 2) má mezi vesnicemi zvanými barkó třináct obcí na obou stranách hranice, od "
                 "Vlkyně přes Hajnáčku po Studenou, Večelkov a Tachty. Šurice, Čamovce, Belina a Šíd mezi nimi nejsou.",
                 "Medvesalju popisuje (s. 14) jako šest vesnic se silným vědomím sounáležitosti. Hajnáčku a Gemerský Jablonec k ní tamní "
                 "lidé nepočítají."])]),
            ("Horehronie", [
                ("Od Polomky na východ zvlášť",
                 ["Kniha z roku 2012 (s. 46) ho z Gemera vyčleňuje, i když Polomka a Telgárt roku 1910 patřily ke gemerské župě. Stejně ho má i dnešní členění."])]),
            ("Lom nad Rimavicou", [
                ("K Horehroní", ["Kniha z roku 2012 (s. 88) ho jmenuje u Horehroní.", f"Stejně ho řadí {DNES}."]),
                ("Ke Gemeru",
                 ["V. Nosáľová (Slovenský národopis 1967, s. 217) ho podle oděvu počítá ke Gemeru, jako okrajovou obec s vazbou na Detvu.",
                  "Roku 1910 patřil ke Gemersko-malohontské župě (J. Majo, s. 775)."])])],
        mapy=["**Mapa podle členění z roku 2025** má Malohont se 45 katastry zvlášť a Novohrad proti tradiční mapě rozšiřuje o šest katastrů na východ."],
        vyrez=(["k:Rimavská Sobota", "k:Tachty", "k:Belina", "k:Drienčany", "k:Fiľakovo", "k:Lom nad Rimavicou"], 6),
        ku=[(["k:Rimavská Sobota"], "středisko Malohontu"),
            (["k:Drienčany", "k:Teplý Vrch"], "členové MAS Malohont, na obou mapách Gemer"),
            (["k:Belina", "k:Čamovce", "k:Nová Bašta", "k:Šíd", "k:Šurice", "k:Tachty"], "roku 1910 gemerský okres Rimavská Seč"),
            (["k:Studená", "k:Večelkov"], "už roku 1910 okres Fiľakovo v Novohradu"),
            (["k:Lom nad Rimavicou"], "Horehronie (2012); gemerský oděv (Nosáľová 1967)")]),
    dict(
        kod="12_gemer_spis_turna", cislo="12", nazev="Turniansko, Úhorná, Hnilec a Medzev",
        podklady=[("pomezi.md", "Gemer, Spiš a Turniansko")],
        uvod="Na východním okraji Gemera leží Turniansko, malá župa připojená v roce 1882 k Abovu, a dvě horské obce na rozhraní se Spiší. Mezi Abovem a Spiší leží německý Medzev. Správa a kultura tu ukazují různými směry.",
        nazory=[("Západ Turnianska (Hrhov, Hrušov, Jablonov nad Turňou)", [
            ("Ke Gemeru podle kultury",
             [f"{KNIHA}, s. 11) to píše o celém Turniansku. Jeho východ s Turňou nad Bodvou je na obou mapách v Abovu.",
             "Popis Abovsko-turnianské župy (red. S. Borovszky, 1896, s. 376–378) uvádí, že obyvatelé Turnianska mají společné rysy s Maďary "
             "východního Gemeru a severního Borsodu. U kroje jmenuje Hrhov a Hrušov spolu se Zádielem a Turňou."]),
            ("K Abovu",
             ["Roku 1910 patřily všechny tři obce k okresu Turňa nad Bodvou v Abovsko-turnianské župě (J. Majo, s. 761).",
              "M. Méry (1984, s. 221–222) má Hrhov a Jablonov v jedné krojové skupině s dalšími obcemi bývalé Abovsko-turnianské župy.",
              f"K Abovu je řadí i {DNES}."])]),
            ("Úhorná", [
                ("Ke Gemeru", ["Obec uvádí příslušnost ke Gemersko-malohontské župě od roku 1881; shoduje se s tím i sčítání 1910 (Majo, s. 777)."]),
                ("Ke Spiši", [f"Tak ji řadí {DNES}.",
                "V. Nosáľová (Slovenský národopis 1967, s. 218, pozn. 15) ji oděvem počítá ke Spiši."])]),
            ("Hnilec", [
                ("Rozdělený řekou",
                 ["Rozvojový program obce rozlišuje gemerské osady Ondrášová a Nový Svet a spišskou osadu pod Spišskou Novou Vsí. Spojily se roku 1926."]),
                ("Ke Gemeru", ["Sčítání 1910 uvádí jméno v okrese Rožňava (Majo, s. 776)."]),
                ("Ke Spiši", [f"Tak ho řadí {DNES}.",
                "Mezi spišská nářečí ho klade G. Múcsková (2009, s. 63–64)."])]),
            ("Medzev a Vyšný Medzev", [
                ("K Abovu", ["Kniha z roku 2012 (s. 11–13) popisuje Medzev v kapitole o Abovu.",
                              f"Roku 1910 patřily k Abovsko-turnianské župě (J. Majo, s. 758). K Abovu je řadí i {DNES}."]),
                ("Ke Spiši", ["S. Kovačevičová (Slovenský národopis 1976, s. 253, pozn. 11) jmenuje Medzev jako obec na jihu Spiše.",
                              "D. B. Gardiner (1997) počítá Medzev a Vyšný Medzev podle německého osídlení k městům dolní Spiše."])])],
        mapy=["**Mapa podle členění z roku 2025** zmenšuje Gemer na východě o těchto pět katastrů."],
        vyrez=(["k:Hrhov", "k:Hrušov|Rožňava", "k:Jablonov nad Turňou", "k:Úhorná", "k:Hnilec", "k:Medzev"], 6),
        ku=[(["k:Hrhov", "k:Hrušov|Rožňava", "k:Jablonov nad Turňou"], "Turniansko; roku 1910 Abovsko-turnianská župa"),
            (["k:Úhorná"], "od roku 1881 gemerská župa"),
            (["k:Hnilec"], "gemerská a spišská část rozdělená řekou"),
            (["k:Medzev", "k:Vyšný Medzev"], "Abov (2012); jih Spiše (Kovačevičová 1976)")]),
    dict(
        kod="13_orava_liptov_spis", cislo="13", nazev="Orava, Liptov a Spiš",
        podklady=[("pomezi.md", "Orava, Liptov a Spiš")],
        uvod="Valaská Dubová leží mezi Oravou a Liptovem, Šuňava mezi Spiší a Liptovem. U první se údaje liší podle období, u druhé stojí proti sobě "
             "bývalá župa, dnešní členění a nářečí obou částí obce. U liptovských Stankovan se liší župa a kroj.",
        nazory=[("Valaská Dubová", [
            ("K Oravě", ["Roku 1910 byla v Oravské župě (J. Majo, s. 808)."]),
            ("K Liptovu", ["Roku 1941 přešla do okresu Ružomberok (obecní historie).", f"K Liptovu ji řadí {DNES}."])]),
            ("Šuňava", [
                ("Ke Spiši",
                 ["Nižná i Vyšná Šuňava byly roku 1910 spišské obce (Majo, s. 817).",
                  f"{KNIHA}, s. 254 a 273) uvádí doklady odtud v kapitole o Spiši."]),
                ("K Liptovu", [f"Tak ji řadí {DNES}."]),
                ("Každá část jinam podle nářečí",
                 ["Přehled nářečí na stránkách obce, založený na textu místního kronikáře z doby kolem roku 1962, připisuje Vyšné silnější liptovský vliv, u Nižné s výhradou převahu spišských prvků. Obce se spojily roku 1974."]),
                ("Jedno nářečí v obou částech",
                 ["G. Múcsková (2009, s. 63) má obě Šuňavy ve společné skupině spišsko-liptovských nářečí. S. Czambel (1906, s. 118–119) "
                  "popisuje v obou stejnou, polsko-slovenskou řeč."])]),
            ("Stankovany", [
                ("K Liptovu", ["Roku 1910 patřily k Liptovské župě (Majo, s. 789).", f"K Liptovu je řadí i {DNES}."]),
                ("K dolní Oravě podle oděvu", ["Vlastivedný slovník obcí na Slovensku píše, že se místní oděv kloní k dolnooravské oblasti Párnice."])])],
        mapy=["**Mapa podle členění z roku 2025** rozšiřuje Liptov proti tradiční mapě o tyto tři katastry."],
        vyrez=(["k:Valaská Dubová", "k:Nižná Šuňava", "k:Vyšná Šuňava", "k:Ružomberok", "k:Stankovany"], 5),
        ku=[(["k:Valaská Dubová"], "roku 1910 Oravská župa, od roku 1941 okres Ružomberok"),
            (["k:Vyšná Šuňava"], "roku 1910 Spišská župa; v nářečí silnější liptovský vliv"),
            (["k:Nižná Šuňava"], "roku 1910 Spišská župa; v nářečí spíš spišské prvky"),
            (["k:Stankovany"], "roku 1910 Liptovská župa; oděv blízký dolní Oravě")]),
    dict(
        kod="14_zamagurie_spis", cislo="14", nazev="Zamagurie a Spiš",
        podklady=[("pomezi.md", "Zamagurie a Spiš")],
        uvod="Zamagurie na sever od Spišské Magury patřilo ke Spišské župě. Prameny se liší v tom, zda k němu počítat i goralské obce pod Tatrami.",
        nazory=[("", [
            ("Užší Zamagurie",
             ["Atlas rozmanitosti Zamaguria (2022, s. 12–14) vymezuje 17 až 18 obcí mezi Spišskou Magurou a Dunajcem.",
              "J. Dudášová-Kriššáková (Goralské nárečia, s. 20) tu jmenuje 15 goralských a tři rusínské lokality. Goralské řadí k severní skupině "
              "spišských goralských nářečí."]),
            ("I Ždiar a Tatranská Javorina",
             [f"Přidávají je {DNES}.",
              "Atlas je do užšího Zamagurí nepočítá, zahrnul je ale do širšího výzkumu 75 obcí, protože goralské osídlení tam pokračuje (s. 13)."]),
            ("Podtatranská trojice ve stejné nářeční skupině",
             ["Dudášová-Kriššáková (s. 22–23) řadí Tatranskou Javorinu, Ždiar a Lendak spolu se Zamagurím k severní skupině goralských nářečí. "
              "Lendak přitom obě členění nechávají na Spiši.",
              "S. Plucińska (2018) píše, že se mužský kroj Jurgowa zčásti podobá kroji Ždiaru a Lendaku.",
              "S. Czambel (1906, s. 63–64) má Lendak a Ždiar mezi obcemi severního Spiše, které označuje za polské."])]),
            ("Malý Lipník", [
                ("K Šariši", ["Roku 1910 patřil k Šarišské župě (J. Majo, s. 827).", f"K Šariši ho řadí i {DNES}."]),
                ("Do širšího okruhu Zamagurí",
                 ["Atlas (s. 13) ho zahrnul do širšího výzkumu, do kterého vybral všechny goralské a rusínské obce okresů Kežmarok a Stará Ľubovňa."])]),
            ("Matiašovce", [
                ("K Zamagurí", ["Goralské nářečí severní skupiny (Dudášová-Kriššáková) i Atlas."]),
                ("Doklady i u Spiše",
                 [f"{KNIHA}, s. 273) cituje výzkum odtud v kapitole o Spiši. Na s. 403 připomíná, že celé Zamagurie patřilo ke Spišské župě."])])],
        mapy=["**Mapa podle členění z roku 2025** má Zamagurie o dva katastry větší, o Ždiar a Tatranskou Javorinu."],
        vyrez=(["@Zamagurie", "k:Tatranská Javorina", "k:Ždiar", "k:Lendak", "k:Malý Lipník"], 4),
        ku=[(["k:Matiašovce"], "goralské nářečí Zamagurí; doklady i v kapitole o Spiši"),
            (["k:Tatranská Javorina", "k:Ždiar"], "goralské osídlení pod Tatrami, širší Zamagurie"),
            (["k:Lendak"], "goralské nářečí severní skupiny jako v Ždiaru"),
            (["k:Malý Lipník"], "roku 1910 Šarišská župa; v širším výzkumu Atlasu")]),
    dict(
        kod="15_saris_abov", cislo="15", nazev="Šariš, Abov a okolí Košic",
        podklady=[("pomezi.md", "Kysak na jižním okraji Šariše; Šariš od Vladiče k Hornádu")],
        uvod="Údolím Hornádu severně od Košic vedla hranice Šarišské a Abovské župy. Dnešní obce tu patří k zázemí Košic a prameny je řadí různě.",
        nazory=[("Kysak", [
            ("K Šariši",
             ["Roku 1910 patřil k okresu Lemešany v Šarišské župě (J. Majo, s. 829–830). Program rozvoje obce (s. 14) uvádí jižní Šariš a zároveň spádovost ke Košicím.",
              "R. Krajčovič (1988, s. 281, podle J. Bilského 2012) vede šarišské nářečí na jihu po Kysak.",
              f"K Šariši ho řadí i {DNES}."]),
            ("Doklad v kapitole o Abovu", [f"{KNIHA}, s. 12) tam zmiňuje kysacké proutěné metly."])]),
            ("Trebejov, Kostoľany nad Hornádom, Malá Vieska, Tepličany a Sokoľ", [
                ("K Šariši", ["Roku 1910 stejný okres jako Kysak.", "Trebejov patřil podle starší vizitace spolu s Kysakem k farnosti Veľká Lodina."]),
                ("K Abovu", [f"Tak je řadí {DNES}.", "Kostoľany, Malá Vieska, Tepličany a Sokoľ tvořily jeden farní obvod (inventář košického archivu)."])]),
            ("Košice a Kavečany", [
                ("K Abovu a Šariši", ["Kniha z roku 2012 (s. 11) počítá Košice k Abovu. Kavečany ležely roku 1910 v Šariši.",
                                      "Krojem patří Kavečany podle M. Méryho (1984, s. 222) do skupiny s Baškou, Košickou Belou, "
                                      "Myslavou a Popročem.",
                                      "Popis Abovsko-turnianské župy (1896, s. 371–372 a 378) uvádí, že vsi kolem Košic osídlili Slováci "
                                      "ze Šariše a jiných krajů a že Slováci v župě mluví většinou šarišsky."]),
                ("Samostatný region", [f"{DNES} vyčleňují Košice i s Kavečany."])])],
        mapy=["**Mapa podle členění z roku 2025** posouvá hranici Šariše na sever mezi Kysak a Trebejov."],
        vyrez=(["k:Kysak", "k:Trebejov", "k:Kavečany", "k:Tepličany", "k:Košická Nová Ves"], 4),
        ku=[(["k:Kysak"], "roku 1910 Šarišská župa; zmíněný i u Abova (2012)"),
            (["k:Trebejov"], "roku 1910 Šarišská župa; s Kysakem jedna farnost"),
            (["k:Kostoľany nad Hornádom", "k:Malá Vieska", "k:Tepličany", "k:Sokoľ"], "roku 1910 Šarišská župa; společný farní obvod"),
            (["k:Kavečany"], "roku 1910 Šarišská župa, dnes Košice"),
            (["k:Košická Nová Ves"], "tradičně Abov, dnes Košice")]),
    dict(
        kod="16_vladica", cislo="16", nazev="Vladiča: Šariš a Horný Zemplín",
        podklady=[("pomezi.md", "Šariš od Vladiče k Hornádu")],
        uvod="Obec Vladiča vznikla ze vsí, mezi kterými vedla hranice Šarišské a Zemplínské župy. Údaje se liší podle roku i podle části obce.",
        nazory=[("", [
            ("K Hornímu Zemplínu",
             ["Nižná a Vyšná Vladiča a obě Driečny jsou v letech 1890 až 1919 v Zemplínské župě (J. Majo, s. 858–859; Vybrané populačné štruktúry obcí, s. 75)."]),
            ("K Šariši",
             [f"Celou obec tam řadí {DNES}.", "V roce 1850 uvádí Vybrané populačné štruktúry obcí všech pět sídel v Šariši. Suchá patřila k Šariši i roku 1910.",
             "Soupis pastýřské kultury Prešovského kraje (2017, s. 42) uvádí, že obě Vladiče, obě Driečny i Suchá patřily roku 1619 k "
             "panství Makovica."]),
            ("Každá část jinam",
             ["Dnešní profil obce spojuje Nižnou Vladiču se Šarišem a Vyšnou se Zemplínem. V roce 1869 je to v soupisech naopak; archivní inventář sčítání 1869 "
              "ale vede Driečnu, Suchou i Vladiču v Šarišské župě."]),
            ("Na rozhraní nářečí",
             ["J. Dudášová-Kriššáková (2023, s. 432) vede hranici západních a východních rusínských nářečí povodím řek Oľka, Chotčanka a "
              "Laborec. Vladiča na Chotčance leží, autorka ji ale nejmenuje."])])],
        mapy=["**Mapa podle členění z roku 2025** má celou obec v Šariši, na mapě tradičních regionů vede hranice skrz ni."],
        vyrez=(["Vladiča"], 8),
        ku=[(["k:Driečna", "k:Vladiča"], "v letech 1890–1919 Zemplínská župa"),
            (["k:Suchá|Stropkov"], "i roku 1910 Šarišská župa")]),
    dict(
        kod="17_zemplin", cislo="17", nazev="Horný a Dolný Zemplín",
        podklady=[("pomezi.md", "Zemplín mezi Sninou a Sobranci")],
        uvod="Zemplín se dělí na horní a dolní. Po obcích jejich hranici uvádí jen soupis z roku 2025, ostatní prameny ji popisují slovně. "
             "Nejasná je hlavně mezi Sninou a Sobrancemi.",
        nazory=[("", [
            ("Ruská Bystrá a Ruský Hrabovec k Hornímu Zemplínu",
             [f"{KNIHA}, s. 105) jmenuje Ruskou Bystrou v kapitole o Horním Zemplíně, v širším výčtu jmen spojených s východoslovanským osídlením.",
              f"Stejně je řadí {DNES}.",
              "Ruská Bystrá je dodnes filiálkou řeckokatolické farnosti Ruský Hrabovec.",
              "F. Virter (Zemplínská župa, 1903, s. 168) píše, že celý sninský okres obývají Rusíni. Ruská Bystrá, Ruský Hrabovec i "
              "Inovce do něj tehdy patřily."]),
            ("Inovce, Podhoroď a Beňatina k Dolnímu Zemplínu",
             [f"Tak je řadí {DNES}.", "Inovce patřily k farnosti Podhoroď, pravoslavná farnost v Inovcích od roku 1998 spravuje Beňatinu."]),
            ("Sobrance a okolí k Dolnímu Zemplínu", [f"Tak je řadí {DNES}."]),
            ("Sobrance a okolí k Hornímu Zemplínu",
             [f"{KNIHA}, s. 105) počítá k Hornímu Zemplínu i někdejší Užskou župu, do které okolí Sobranců patřilo, a jmenuje u něj Remetské Hámre (s. 106)."]),
            ("Podle okresů společně",
             ["Roku 1910 patřily Inovce, Ruská Bystrá i Ruský Hrabovec k okresu Snina v Zemplínské župě (J. Majo, s. 861–862), dnes všechny leží v okrese Sobrance. Podhoroď "
              "a Beňatina byly roku 1910 v okrese Sobrance v Užské župě (s. 853)."]),
            ("Starší farní vazba na sever",
             ["Soupis z roku 1746 uvádí Inovce jako mateřskou farnost Hrabové Roztoky, která leží v Horním Zemplíně."]),
            ("Rozhraní řeči",
             ["O. Broch (1897, mapa za s. 8) klade Ruský Hrabovec do čistě rusínského území, Ruskou Bystrou, Podhoroď a Beňatinu do smíšeného pásu.",
              "S. Czambel (1906, s. 56 a 76) má Podhoroď za krajní východoslovenskou obec a Inovce za rusínské."])])],
        mapy=["**Obě mapy** tu vedou stejnou hranici."],
        vyrez=(["k:Ruská Bystrá", "k:Beňatina", "k:Hrabová Roztoka", "k:Podhoroď", "k:Ruský Hrabovec", "k:Sobrance", "k:Remetské Hámre"], 6),
        ku=[(["k:Ruská Bystrá"], "zmíněná u Horního Zemplína (2012); farnost Ruský Hrabovec"),
            (["k:Ruský Hrabovec"], "roku 1910 okres Snina"),
            (["k:Inovce"], "roku 1910 okres Snina; farnost Podhoroď"),
            (["k:Podhoroď", "k:Beňatina"], "farní vazby s Inovcemi"),
            (["k:Hrabová Roztoka"], "roku 1746 pod farností Inovce"),
            (["k:Sobrance"], "Užská župa; Dolný Zemplín (2025)"),
            (["k:Remetské Hámre"], "jmenované u Horního Zemplína (2012); Dolný Zemplín (2025)")]),
]

SU = sporna_uzemi.Sporna(
    MAPA, BODY, barvy=MAPA.BARVY_TRADICNI, druhe=("region_2025", "mapa B (dnešní)", "hranice regionů na mapě B"), nadpis_v_mape="mapa A (tradiční)",
    tiraz="Podkladová data: ZBGIS® © GKÚ Bratislava, 2026 (CC BY 4.0), OpenStreetMap (ODbL); upraveno: výběr, generalizace",
    uvod="Území, na jejichž zařazení se prameny neshodnou. U každého jsou jednotlivé názory: kdo je zastává a o co se opírají. Pořadí názorů "
         "nevyjadřuje jejich váhu. Slovensko má dvě mapy, A s tradičními regiony první poloviny 20. století a B s dnešními kulturními regiony; "
         "tabulky uvádějí obě. Z publikace *Kultúrne regióny Slovenska* (Štatistický úrad SR, 2025) je tu zařazení jen u jmenovaných katastrů. "
         "Katastr je slovensky *katastrálne územie*.")

if __name__ == "__main__":
    SU.hlavni(sys.argv[1:])
