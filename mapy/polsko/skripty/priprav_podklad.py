#!/usr/bin/env python3
"""Připraví podklad mapy Polska ve stejných vrstvách, jaké pro mapy v ČR píše skripty/priprav_podklad.py.

Vstup : gis/regiony_navrh.gpkg (navrh_regionu.py), gis/gugik_bdoo/ (voda, silnice, železnice a sídla z BDOO, GUGiK),
        z OpenStreetMap gis/osm_hranice_statu/, osm_pobrezi/, osm_vodstvo/ a osm_sidla/ (okolí Polska) a gis/copernicus_dem_glo30/
        v kořeni projektu (reliéf); stáhne je skripty/stahni_podklady.py polsko overpass dem
Výstup: gis/podklad_mapy_TM.gpkg a gis/relief_TM.npz

Čím se liší od map v ČR: všechno uvnitř Polska je z dat GUGiK, okolí z OpenStreetMap; silnice a železnice jsou jen v Polsku. Vrstva ku obsahuje gminy a u dělených gmin vsi, vrstva obce
celé gminy, vrstva okresy powiaty. Sloupec status má 3 u měst a 4 u měst s právy powiatu.

Spuštění z kořene projektu:  .venv/bin/python -I mapy/polsko/skripty/priprav_podklad.py
"""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "skripty"))
sys.path.append(str(Path(__file__).resolve().parent))
import json
import geopandas as gpd
import numpy as np
import pandas as pd
import shapely
from shapely.geometry import LineString, Point
from shapely.ops import polygonize, unary_union
import gugik
import katalog
import priprav_podklad as P
from koncept_prehledny import MORE

MAPA = katalog.mapa_skriptu(__file__)
SILNICE = {"autostrada": "motorway", "droga ekspresowa": "trunk", "droga główna ruchu przyśpieszonego": "primary"}


def osm(slozka, soubor=None):
    return json.loads((MAPA.GIS / slozka / f"{soubor or slozka}.json").read_text(encoding="utf-8"))["elements"]


def cara(prvek):
    return LineString([(p["lon"], p["lat"]) for p in prvek["geometry"]])


def more_osm(ram):
    """Moře a zálivy v rámu podle pobřežních čar OSM; ty mají moře vždy po pravé straně."""
    prvky = osm("osm_pobrezi")
    c = gpd.GeoSeries([cara(e) for e in prvky if e["tags"].get("natural") == "coastline"], crs=4326).to_crs(MAPA.TM)
    c = c[c.intersects(ram)]
    plochy = gpd.GeoSeries(list(polygonize(unary_union([ram.boundary, *c]))), crs=MAPA.TM)
    a = np.concatenate([np.hstack([k[:-1], k[1:]]) for k in (shapely.get_coordinates(g) for g in c)])
    d = np.hypot(a[:, 2] - a[:, 0], a[:, 3] - a[:, 1])
    a, d = a[d > 5], d[d > 5]
    vpravo = shapely.points((a[:, 0] + a[:, 2]) / 2 + (a[:, 3] - a[:, 1]) / d, (a[:, 1] + a[:, 3]) / 2 - (a[:, 2] - a[:, 0]) / d)
    vlevo = shapely.points((a[:, 0] + a[:, 2]) / 2 - (a[:, 3] - a[:, 1]) / d, (a[:, 1] + a[:, 3]) / 2 + (a[:, 2] - a[:, 0]) / d)
    hlasy = [np.bincount(shapely.STRtree(b).query(plochy.values, predicate="contains")[0], minlength=len(plochy)) for b in (vpravo, vlevo)]
    casti = list(plochy[hlasy[0] > hlasy[1]])
    for e in prvky:      # zálivy Rujány, které OSM vede jako jezera
        if e["type"] == "relation" and "Bodden" in e["tags"].get("name", ""):
            vnejsi = [cara(m) for m in e["members"] if m.get("role") == "outer"]
            casti += list(gpd.GeoSeries(list(polygonize(unary_union(vnejsi))), crs=4326).to_crs(MAPA.TM))
    return unary_union(casti).intersection(ram)


def reky_okoli(doma, okno):
    """Řeky za hranicí: celé toky z OSM bez částí, které leží v Polsku nebo jdou po hraničním toku z BDOO."""
    r = gpd.GeoDataFrame([{"nazev": e["tags"]["name"], "geometry": cara(e)} for e in osm("osm_vodstvo")], crs=4326).to_crs(MAPA.TM)
    r = P.reky_podle_jmen(MAPA, r, okno, "osm")
    r["trida"] = r["nazev"].map(MAPA.REKY_OKOLI).fillna(2).astype(int)
    r["geometry"] = r.geometry.simplify(30).difference(doma.simplify(30).buffer(400))
    r["nazev"] = ""
    return r[r.length > 2000]


def voda(okno, polsko, more, uloz):
    """Vrstvy reky a nadrze; moře je mezi vodními plochami."""
    r = gugik.bdoo("OT_SWRS_L", ["nazwa", "rodzaj"]).rename(columns={"nazwa": "nazev"})
    r = r[(r["rodzaj"] == "rzeka") & r["nazev"].notna()]
    r = r[r.length.groupby(r["nazev"]).transform("sum") >= MAPA.REKY_MIN_KM * 1000]
    r = P.reky_podle_jmen(MAPA, r[["nazev", "geometry"]].to_crs(MAPA.TM), okno, "bdoo")
    uloz(pd.concat([r, reky_okoli(unary_union([polsko, *r.geometry]), okno)], ignore_index=True), "reky")
    n = gugik.bdoo("OT_PTWP_A", ["nazwa", "rodzaj"]).rename(columns={"nazwa": "nazev", "rodzaj": "typ_vp_p"})
    n = n[(n["typ_vp_p"] != "woda płynąca") & (n.area > MAPA.NADRZE_MIN_M2)].to_crs(MAPA.TM)
    morske = n["typ_vp_p"] == "woda morska"
    more = unary_union([more, *n[morske].geometry]).buffer(50).buffer(-50)      # spáry mezi oběma zdroji
    more = gpd.GeoDataFrame({"nazev": [""], "typ_vp_p": [MORE]}, geometry=[more], crs=MAPA.TM).explode(ignore_index=True)
    uloz(pd.concat([n[~morske & n.intersects(okno)], more[more.area > 1e6]], ignore_index=True), "nadrze")


def cary(trida, sloupec, preved, okno, vrstva, uloz):
    g = gugik.bdoo(trida, [sloupec])
    g["typ"] = g[sloupec].map(preved)
    g = g[g["typ"].notna()].to_crs(MAPA.TM).dissolve("typ", as_index=False)
    g["geometry"] = g.geometry.intersection(okno).apply(P.spoj).simplify(50)
    uloz(g[["typ", "geometry"]], vrstva)


def sidla_okoli(st, okno):
    """Města za hranicí z OSM, polsky, pokud mají polské jméno."""
    radky = []
    for e in osm("osm_sidla", "osm_sidla_vrcholy"):
        t = e["tags"]
        obyv = "".join(z for z in t["population"].split(".")[0] if z.isdigit())
        latinkou = t["name"] if t["name"].isascii() or max(t["name"]) < "\u0250" else t.get("name:en")
        if obyv and (jmeno := t.get("name:pl") or latinkou):
            radky.append({"nazev": MAPA.JMENA_SIDEL.get(jmeno, jmeno), "place": t["place"], "obyv": int(obyv), "geometry": Point(e["lon"], e["lat"])})
    s = gpd.GeoDataFrame(radky, crs=4326).to_crs(MAPA.TM)
    s = gpd.sjoin(s[s.within(okno)], st[["kod", "geometry"]], predicate="within").rename(columns={"kod": "stat"})
    return s[s["stat"] != "PL"].drop(columns="index_right").assign(region="", status="")


def sidla(ku, st, okno, uloz):
    s = gugik.bdoo("OT_ADMS_P", ["nazwa", "rodzaj", "liczbaMieszkancow"]).to_crs(MAPA.TM)
    s["obyv"] = pd.to_numeric(s["liczbaMieszkancow"], errors="coerce").fillna(0).astype(int)
    s = s[(s["rodzaj"] == "miasto") | (s["obyv"] <= gugik.NEJVETSI_VES)].reset_index(drop=True)
    s["place"] = np.where(s["rodzaj"] == "wieś", "village", np.where(s["obyv"] >= 100000, "city", "town"))
    kde = gpd.sjoin(s[["geometry"]], ku[["region", "status", "geometry"]], how="left", predicate="within")
    kde = kde[~kde.index.duplicated()]
    s = s.assign(nazev=s["nazwa"], stat="PL", region=kde["region"].fillna(""), status=kde["status"].fillna(""))
    s = pd.concat([s[["nazev", "place", "obyv", "stat", "region", "status", "geometry"]], sidla_okoli(st, okno)], ignore_index=True)
    uloz(s, "sidla")


def main():
    MAPA.PODKLAD.unlink(missing_ok=True)

    def uloz(gdf, vrstva):
        gdf.to_file(MAPA.PODKLAD, layer=vrstva, driver="GPKG")
        print(f"  {vrstva}: {len(gdf)}")

    ku = gpd.read_file(MAPA.REGIONY_GPKG, layer="KU_navrh").to_crs(MAPA.TM)
    for c in ku.columns:
        if ku[c].dtype == object:
            ku[c] = ku[c].fillna("")
    okno = P.okno_mapy(MAPA)
    uloz(ku, "ku")
    uloz(gpd.read_file(MAPA.REGIONY_GPKG, layer="regiony_navrh").to_crs(MAPA.TM), "regiony")
    obrys = gpd.read_file(MAPA.REGIONY_GPKG, layer="obrys").to_crs(MAPA.TM)
    uloz(obrys, "obrys")
    # gmina má kraj své největší části
    hlavni = ku.assign(a=ku.area).sort_values("a", ascending=False).drop_duplicates(["OBEC", "OKRES"]).set_index(["OBEC", "OKRES"])
    obce = ku.dissolve(["OBEC", "OKRES"], aggfunc={"KOD": "min", "obyv": "sum", "status": "max"})
    obce = obce.join(hlavni[["region", "podoblast"]]).reset_index().rename(columns={"OBEC": "NAZEV", "status": "STATUS_KOD"})
    uloz(obce[["KOD", "NAZEV", "OKRES", "obyv", "STATUS_KOD", "region", "podoblast", "geometry"]], "obce")
    uloz(ku.dissolve("OKRES", as_index=False)[["OKRES", "geometry"]].rename(columns={"OKRES": "NAZEV"}).assign(KOD=lambda d: d["NAZEV"]),
         "okresy")
    polsko, ram = obrys.geometry.union_all(), okno.buffer(20000)
    more = more_osm(ram).simplify(30)
    souse = [g for g in shapely.get_parts(ram.difference(more).difference(polsko)) if g.area > 2e6]      # bez ostrůvků a úlomků u pobřeží
    st = P.staty(MAPA, unary_union([polsko, *souse]), polsko, "PL", MAPA.NAZEV_DOMACI)
    st["geometry"] = st.geometry.simplify(100)
    uloz(st, "staty")
    voda(okno, polsko, more, uloz)
    cary("OT_SKDR_L", "klasaDrogi", SILNICE, okno, "silnice", uloz)
    cary("OT_SKTR_L", "rodzajPojazduSzynowego", {"kolej": "rail"}, okno, "zeleznice", uloz)
    sidla(ku, st, okno, uloz)
    uloz(gpd.GeoDataFrame({"nazev": pd.Series(dtype=str), "vyska": pd.Series(dtype=float)}, geometry=gpd.GeoSeries([], crs=MAPA.TM)), "vrcholy")
    P.relief(MAPA, okno)


if __name__ == "__main__":
    main()
