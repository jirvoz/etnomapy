"""Čtení dat polského úřadu GUGiK pro skripty mapy Polska: hranice z PRG, voda, doprava a sídla z BDOO 1 : 250 000."""
from pathlib import Path
import tempfile
import zipfile

import geopandas as gpd
import pandas as pd

GIS = Path(__file__).resolve().parents[1] / "gis"
PRG = GIS / "gugik_prg/00_jednostki_administracyjne.zip"
BDOO = GIS / "gugik_bdoo/Polska_BDOO_2026.zip"
CRS = 2180
NEJVETSI_VES = 20000      # vesnice s větším počtem obyvatel je v BDOO chyba (Smogorzów 517 504)


def prg(vrstva):
    """Vrstva PRG (např. A03_Granice_gmin): kód, jméno a plocha v EPSG:2180."""
    g = gpd.read_file(f"zip://{PRG}!{vrstva}.shp", columns=["JPT_KOD_JE", "JPT_NAZWA_"])
    g = g.rename(columns={"JPT_KOD_JE": "kod", "JPT_NAZWA_": "nazev"})[["kod", "nazev", "geometry"]]
    g["nazev"] = g["nazev"].fillna("").str.strip()
    return g.to_crs(CRS)


def bdoo(trida, sloupce):
    """Prvky jedné třídy BDOO (např. OT_SWRS_L) ze všech vojvodství dohromady; chybějící sloupce jsou prázdné."""
    casti = []
    with tempfile.TemporaryDirectory(dir=GIS) as tmp, zipfile.ZipFile(BDOO) as vnejsi:
        for jmeno in sorted(vnejsi.namelist()):
            with vnejsi.open(jmeno) as f, zipfile.ZipFile(f) as vnitrni:
                gml = [n for n in vnitrni.namelist() if n.endswith(f"__{trida}.gml")]
                if not gml or vnitrni.getinfo(gml[0]).file_size < 1000:      # vojvodství bez prvků této třídy
                    continue
                cesta = Path(tmp) / f"{Path(jmeno).stem}_{trida}.gml"
                cesta.write_bytes(vnitrni.read(gml[0]))
            g = gpd.read_file(cesta)
            casti.append(g.reindex(columns=[*sloupce, "geometry"]).set_geometry("geometry", crs=CRS))
    return pd.concat(casti, ignore_index=True)
