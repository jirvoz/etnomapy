#!/usr/bin/env python3
"""Gminy a vsi Polska a jejich zařazení do národopisných krajů.

Nejmenší jednotkou mapy je gmina (obec, často s mnoha vesnicemi). Gminy ze seznamu seznamy_obci/delene_gminy.csv se dělí
na jednotlivé vsi (obręby, obdoba katastrů): jen tam prameny vyjmenovávají vesnice a hranice kraje gminou prochází. Ve vrstvách
mapy je pak ve sloupci NAZEV ves, ve sloupci OBEC gmina; u nedělené gminy je v obou gmina. OKRES je powiat (stejnojmenné
powiaty rozlišuje vojvodství v závorce), OBVOD vojvodství. Venkovská gmina, která se jmenuje jako město ve stejném powiatu,
má u jména „(gmina wiejska)“.

Vstup : gis/gugik_prg/ (hranice gmin a obrębů, PRG) a gis/gugik_bdoo/ (sídla s počty obyvatel, BDOO), obojí GUGiK;
        seznamy_obci/delene_gminy.csv (KOD;gmina;powiat;duvod), seznamy_obci/pravidla_zarazeni.csv
        (uroven;jmeno;okres;region;podoblast;prechod;opora) a výjimky seznamy_obci/zarazeni_KU.csv (nepovinné)
Výstup: gis/regiony_navrh.gpkg, seznamy_obci/navrh_prirazeni_KU.csv

Spuštění z kořene projektu:  .venv/bin/python -I mapy/polsko/skripty/navrh_regionu.py
"""
from pathlib import Path
import re
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "skripty"))
sys.path.append(str(Path(__file__).resolve().parent))
import geopandas as gpd
import pandas as pd
import shapely
import gugik
import katalog
import uzemi

MAPA = katalog.mapa_skriptu(__file__)
WOJ = {"02": "dolnośląskie", "04": "kujawsko-pomorskie", "06": "lubelskie", "08": "lubuskie", "10": "łódzkie", "12": "małopolskie",
       "14": "mazowieckie", "16": "opolskie", "18": "podkarpackie", "20": "podlaskie", "22": "pomorskie", "24": "śląskie",
       "26": "świętokrzyskie", "28": "warmińsko-mazurskie", "30": "wielkopolskie", "32": "zachodniopomorskie"}


def jmeno_vsi(s):
    """Jméno obrębu bez čísel a kódů, s velkými začátečními písmeny."""
    s = re.sub(r"\s*\d{6}_\d.*$|\s+1:\d+$|\s+(?:I|II)$", "", s).strip()
    s = s.title() if s.isupper() else s
    return re.sub(r"(?<=[\s-])(Nad|Pod|Przy|W|Do)(?=\s)", lambda m: m[0].lower(), s)


def jednotky():
    """Gminy, vybrané rozdělené na vsi: KOD, NAZEV, OBEC, OKRES, OBVOD, status (4 město s právy powiatu, 3 město, 2 ostatní)
    a obyv (součet obyvatel sídel z BDOO)."""
    g = gugik.prg("A03_Granice_gmin")
    powiaty = gugik.prg("A02_Granice_powiatow")
    jm = powiaty["nazev"].str.removeprefix("powiat ")
    jm[jm.duplicated(keep=False)] += " (" + powiaty["kod"].str[:2].map(WOJ) + ")"
    g["OKRES"] = g["kod"].str[:4].map(dict(zip(powiaty["kod"], jm)))
    g["OBVOD"] = g["kod"].str[:2].map(WOJ)
    dvoji = g.duplicated(["nazev", "OKRES"], keep=False) & (g["kod"].str[6] == "2")
    g.loc[dvoji, "nazev"] += " (gmina wiejska)"
    g["status"] = g["kod"].str[6].map({"1": "3", "3": "3"}).fillna("2").where(g["kod"].str[2:4].astype(int) < 60, "4")
    voda = gugik.bdoo("OT_PTWP_A", ["rodzaj"])
    more = shapely.make_valid(voda[voda["rodzaj"] == "woda morska"].geometry.union_all())      # PRG vede hranice gmin i přes moře a zálivy
    g["geometry"] = shapely.make_valid(g.geometry.values)
    u_more = g.intersects(more)
    g.loc[u_more, "geometry"] = g.geometry[u_more].difference(more)

    delene = pd.read_csv(MAPA.SEZNAMY / "delene_gminy.csv", sep=";", dtype=str, comment="#")["KOD"]
    if cizi := set(delene) - set(g["kod"]):
        raise SystemExit(f"delene_gminy.csv: neznámé kódy gmin: {', '.join(sorted(cizi))}")
    o = gugik.prg("A06_Granice_obrebow_ewidencyjnych")
    o["gmina"] = o["kod"].str[:6].map({k[:6]: k for k in delene})
    o = o[o["gmina"].notna()].copy()
    o["geometry"] = shapely.make_valid(o.geometry.values)
    o = o.merge(g.drop(columns="geometry").rename(columns={"kod": "gmina", "nazev": "OBEC"}), on="gmina")
    mesto = o["kod"].str[7].isin(["1", "4"])
    o["NAZEV"] = o["nazev"].map(jmeno_vsi).where(~mesto, o["OBEC"])
    o.loc[~mesto, "status"] = "2"
    cisla = o["NAZEV"].str.fullmatch(r"[\d\W]*")
    o.loc[cisla, "NAZEV"] = "obręb " + o.loc[cisla, "kod"].str.split(".").str[-1]
    o = o.dissolve(["gmina", "NAZEV"], as_index=False, aggfunc={"kod": "min", "OBEC": "first", "OKRES": "first", "OBVOD": "first", "status": "max"})
    dvoji = o.duplicated(["NAZEV", "OKRES"], keep=False)
    o.loc[dvoji, "NAZEV"] += " (" + o.loc[dvoji, "OBEC"] + ")"

    cele = g[~g["kod"].isin(set(delene))].assign(OBEC=lambda d: d["nazev"]).rename(columns={"nazev": "NAZEV"})
    ku = pd.concat([cele, o.drop(columns="gmina")], ignore_index=True).rename(columns={"kod": "KOD"})
    sidla = gugik.bdoo("OT_ADMS_P", ["rodzaj", "liczbaMieszkancow"])
    sidla["n"] = pd.to_numeric(sidla["liczbaMieszkancow"], errors="coerce").fillna(0)
    sidla.loc[(sidla["rodzaj"] == "wieś") & (sidla["n"] > gugik.NEJVETSI_VES), "n"] = 0
    kde = gpd.sjoin(sidla[["n", "geometry"]], ku[["geometry"]], predicate="within")
    ku["obyv"] = kde.groupby("index_right")["n"].sum().reindex(ku.index).fillna(0).astype(int)
    print(f"  gmin: {len(g)}, z toho dělených {len(delene)}; jednotek mapy: {len(ku)}; obyvatel: {ku['obyv'].sum():,}")
    return ku[["KOD", "NAZEV", "OBEC", "OKRES", "OBVOD", "status", "obyv", "geometry"]]


def main():
    ku = jednotky()
    ku["region"] = uzemi.NEZARAZENO
    ku = uzemi.prirad_pravidla(ku, MAPA.SEZNAMY / "pravidla_zarazeni.csv", ku["KOD"] != "")
    ku = uzemi.prirad(ku, MAPA.SEZNAMY / "zarazeni_KU.csv")
    uzemi.ostruvky(ku, mez_km2=150)
    uzemi.zapis(MAPA, ku)


if __name__ == "__main__":
    main()
