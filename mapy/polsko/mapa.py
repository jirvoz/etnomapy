"""Mapa Polska: všechno, čím se liší od ostatních map projektu a co potřebuje víc skriptů najednou.

Podklady a prameny popisuje README.md v této složce, význam hodnot mapy/slovacko/mapa.py.
"""
NAZEV = "Polsko"
NAZEV_2P = "Polska"
NAZEV_DOMACI = "Polsko"      # domácí stát ve vrstvě staty
HRANICE_DOMACI = ""
STATUS_ZDROJ = ("PRG", "(GUGiK)")
PORADI = 7
NA_WEB = True

VERZE = "prosinec 2026"
DATUM = "27. 12. 2026"

# --- zobrazení a výřez
STRED_TM = (19.40, 52.00)
OKRAJ = 35000
ZJEDNODUSENI = 60              # o kolik metrů se zjednoduší hranice gmin a vsí (0 = plné rozlišení)

# --- kraje (zařazení: seznamy_obci/pravidla_zarazeni.csv); jméno do mapy polsky, v legendě s českým v závorce
CESKY = {"Pomorze": "Pomoří", "Ziemia chełmińska i dobrzyńska": "Chełmińsko a Dobrzyńsko", "Kujawy": "Kujavy",
         "Wielkopolska": "Velkopolsko", "Sieradzkie i Łęczyckie": "Sieradzko a Łęczycko", "Mazowsze": "Mazovsko",
         "Podlasie i Suwalszczyzna": "Podlasí a Suwalsko", "Lubelszczyzna": "Lublinsko", "Chełmszczyzna": "Chełmsko",
         "Małopolska": "Malopolsko", "Góralszczyzna": "goralé", "Ziemia przemyska i sanocka": "Přemyšlsko a Sanocko",
         "Górny Śląsk i Opolszczyzna": "Horní Slezsko a Opolsko", "Śląsk Cieszyński": "Těšínské Slezsko",
         "Łemkowie, Bojkowie, Rusini": "Lemkové, Bojkové, Rusíni", "Warmia": "jižní Warmie", "Mazury": "Mazury",
         "Dolny Śląsk": "Dolní Slezsko", "Ziemia Lubuska": "Lubušsko", "Pomorze Zachodnie": "Západní Pomořansko",
         "Żuławy i Gdańsk": "delta Visly a Gdaňsk", "Dawne Prusy Wschodnie": "sever bývalého Východního Pruska"}
REGIONY = list(CESKY)
LEGENDA = REGIONY
BARVY = {"Pomorze": "#6fa6c4", "Ziemia chełmińska i dobrzyńska": "#b7cf8f", "Kujawy": "#6fae93", "Wielkopolska": "#94b96f",
         "Sieradzkie i Łęczyckie": "#ead27a", "Mazowsze": "#eeae78", "Podlasie i Suwalszczyzna": "#b99bd0", "Lubelszczyzna": "#d9b98a",
         "Chełmszczyzna": "#c79a5b", "Małopolska": "#dd8f7b", "Góralszczyzna": "#c25f52", "Ziemia przemyska i sanocka": "#cdbb74",
         "Górny Śląsk i Opolszczyzna": "#c9809c", "Śląsk Cieszyński": "#a65f86", "Łemkowie, Bojkowie, Rusini": "#8d7cc0",
         "Warmia": "#7fb7c0", "Mazury": "#93aede", "Dolny Śląsk": "#dcd3cd", "Ziemia Lubuska": "#d3d8c8",
         "Pomorze Zachodnie": "#ccd6db", "Żuławy i Gdańsk": "#c9dcd8", "Dawne Prusy Wschodnie": "#d5d3df",
         "nezařazeno": "#f3efe6"}
# kraje a skupiny, jejichž obyvatelé ve 40. letech 20. století z velké části odešli nebo byli vysídleni
PO_1945 = ("Dolny Śląsk", "Ziemia Lubuska", "Pomorze Zachodnie", "Żuławy i Gdańsk", "Dawne Prusy Wschodnie", "Warmia", "Mazury",
           "Łemkowie, Bojkowie, Rusini", "Powiśle", "Krajna złotowska", "Kaszuby bytowskie", "Słowińcy (do 1945)", "Głubczyckie",
           "Morawcy (do 1945)")
PRECHODNE_REGIONY = {}
POPISY_NUTNE = ()
OKRSKY_BEZ_POPISKU = ()

# --- okolí mapy
OKOLI = []
OKOLI_OBLAST = {}
STATY_POPIS = [(16.35, 49.82, "Č E S K O"), (19.2, 48.98, "S L O V E N S K O"), (14.45, 51.5, "N Ě -\nM E C K O"),
               (23.9, 50.15, "U K R A -\nJ I N A"), (24.28, 53.3, "B Ě L O -\nR U S K O"), (23.35, 54.62, "L I T V A"), (21.45, 54.5, "R U S K O"),
               (16.6, 54.95, "B A L T S K É   M O Ř E")]
JMENA_SIDEL = {}
VELKA_MESTA = {"Warszawa", "Kraków", "Łódź", "Wrocław", "Poznań", "Gdańsk", "Szczecin", "Bydgoszcz", "Lublin", "Białystok", "Katowice",
               "Rzeszów", "Olsztyn", "Kielce", "Opole", "Toruń"}

# --- podklad
SOUSEDI = {"CZ": ("Česko", (16.30, 50.10)), "SK": ("Slovensko", (19.80, 49.10)), "DE": ("Německo", (14.10, 52.00)),
           "UA": ("Ukrajina", (24.00, 50.10)), "BY": ("Bělorusko", (24.00, 52.80)), "LT": ("Litva", (23.60, 54.40)),
           "RU": ("Rusko", (21.20, 54.60)), "AT": ("Rakousko", (15.30, 48.65))}
OSM_STAZENO = "27. 12. 2026"
OSM_JEN_OKOLI = True             # z OpenStreetMap je jen okolí Polska, uvnitř jsou data GUGiK
REKY_MIN_KM = 60                # kratší toky (délka v Polsku) se vynechají
REKY_TRIDY = {"Wisła": 5, "Odra": 5, "Warta": 4, "Bug": 4, "Narew": 4, "San": 4, "Noteć": 3, "Pilica": 3, "Wieprz": 3, "Bóbr": 3,
              "Nysa Kłodzka": 3, "Dunajec": 3, "Pisa": 3, "Biebrza": 3, "Drwęca": 3, "Brda": 3, "Prosna": 3, "Łyna": 3, "Wda": 2}
# řeky za hranicí, z OSM (jméno tam: třída); jméno se do mapy nepíše
REKY_OKOLI = {"Labe": 4, "Elbe": 4, "Vltava": 4, "Odra": 4, "Dyje": 3, "Morava": 3, "Váh": 4, "Hron": 3, "Hornád": 3, "Nemunas": 4,
              "Нёман": 4, "Neris": 3, "Дністер": 4, "Havel": 3, "Spree": 3, "Преголя": 3, "Западный Буг": 4, "Заходні Буг": 4,
              "Західний Буг": 4, "Lužická Nisa": 3, "Lausitzer Neiße": 3, "Стир": 3, "Горинь": 3, "Прип'ять": 3}
NADRZE_MIN_M2 = 4000000
RELIEF_KROK = 300.0             # rozlišení výškového modelu v metrech
DEM_KROK = 3 / 3600             # krok čtení dlaždic ve stupních
DEM_MORE = ("N55E016", "N55E017", "N55E018", "N55E019")      # dlaždice jen s mořem, Copernicus DEM je nemá
