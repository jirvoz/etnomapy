# Polsko – podklady

Stránka: https://etnomapy.kosarky.cz/polsko/

Mapa národopisných krajů Polska (kód `polsko`): 22 krajů a uvnitř nich skupiny a malé kraje. Texty na mapě jsou česky, jména krajů,
skupin a sídel polsky; legenda přidává česká jména krajů v závorce.

Postup od podkladů k mapě je v `AGENTS.md`, oddíl 4.

## 1. Co je připravené

| co | kde |
|---|---|
| nastavení mapy | `mapa.py` (česká jména `CESKY`, barvy `BARVY`, šrafované kraje `PO_1945`) |
| hranice gmin a vesnic, voda, silnice, sídla | `gis/gugik_prg/`, `gis/gugik_bdoo/`; čte je `skripty/gugik.py` |
| okolí Polska z OpenStreetMap | `gis/osm_hranice_statu/`, `gis/osm_pobrezi/`, `gis/osm_vodstvo/`, `gis/osm_sidla/` |
| území: 2 479 gmin, z nich 87 rozdělených na vesnice (seznam `seznamy_obci/delene_gminy.csv`) | `skripty/navrh_regionu.py` → `gis/regiony_navrh.gpkg` |
| zařazení gmin a vesnic s oporou v pramenech | **`seznamy_obci/pravidla_zarazeni.csv`**; výjimky lze psát do `zarazeni_KU.csv` |
| podklad pro kresbu ve stejných vrstvách jako u map v ČR | `skripty/priprav_podklad.py` → `gis/podklad_mapy_TM.gpkg`, `gis/relief_TM.npz` |
| sporná území: názory pramenů, detailní mapy a tabulky po obcích | `skripty/sporne_prehled.py` → `sporne_body/PREHLED.md`, `sporne_body/mapy/` |
| mapa „přehledná“ (A3, 1 : 2 500 000) | `skripty/koncepty.py` → `koncepty/` |
| texty webové stránky | `web_obsah.py` |

Jednotkou mapy je gmina, u dělených gmin vesnice (obręb). Vrstva katastrů obsahuje obojí, sloupec `OKRES` je powiat. Gminy stejného jména
v různých vojvodstvích rozlišuje závorka u powiatu, městskou a venkovskou gminu přípona „(gmina wiejska)“.

Okolí Polska (hranice mezi sousedními státy, pobřeží, větší řeky a města) je z OpenStreetMap, reliéf z Copernicus DEM GLO-30. Stáhne je
`skripty/stahni_podklady.py polsko overpass dem`. Silnice a železnice jsou v podkladu jen v Polsku, mapa je nekreslí.

## 2. Jak jsou vedené hranice

- **Velké kraje** nevycházejí z jednoho autora. Vedou po dnešních gminách podle historických správních hranic: vojvodství 16. století, celky z doby
  záborů kolem roku 1900 a předválečná státní hranice (Atlas Fontium, Instytut Historii PAN, CC BY 4.0). Jsou proto přibližné; prameny se shodují
  na jádrech krajů, ne na okrajích.
- **Skupiny a malé kraje** (sloupec `podoblast`) jen tam, kde pramen vyjmenovává nebo vymezuje obce. Pramen je u každého pravidla ve sloupci `opora`.
  Obec mezi vesnicemi z výčtu, kterou výčet nejmenuje, patří ke skupině okolí; je to u ní napsané.
- **Kraje osídlené po roce 1945** mají šrafu a jméno kraje. Jižní Warmie, Mazury, Powiśle, Złotowsko, Bytowsko, Slovinci a Hlubčicko mají barvu i šrafu,
  Horní Slezsko a Opolsko jen barvu.
- **Lemkové, Bojkové a Rusíni** mají barvu a šrafu: jde o stav do roku 1947.
- **Chełmsko a Přemyšlsko** jsou obyčejné kraje; výměnu obyvatel popisují sporná území.
- **Moravci** jsou vymezení podle toho, za koho se lidé měli (M. Kowalski 2016, s. 121), ne podle nářečí.
- **Přechodná pásma**: pás na sever od goralů (R. Reinfuss 1946), okraj Rzeszowiaků (F. Kotula 1951 a 1955), osm vesnic mezi Babohorci a Kliščáky, levý břeh Pilice,
  východ Podlasí, okraje Kašub, Kociewí a Borů Tucholských a další.

## 3. Omezení pramenů

- Lasowiaci, Pogórzané, Dolinané, krzczonowský kroj a kroje Horního Slezska vyznačené nejsou: použitelný výčet obcí k nim chybí.
- Rzeszowiaci stojí na sešitech F. Kotuly (1951, 1955); u Przeworska uvádí jen slovní hranici, ne vesnice. Skupina leží ve dvou velkých krajích.
- Vymezení Moravců stojí hlavně na jednom článku (Kowalski 2016) a vlastní jméno Slovinců na jednom svědkovi (Hilferding 1856).
- Mapa J. Kamockého a M. Skawińského (2021) je chráněná; sloužila jen k porovnání.
