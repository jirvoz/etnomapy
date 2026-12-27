#!/usr/bin/env python3
"""Podoba mapy Polska (A3, PNG + PDF + SVG): národopisné kraje, uvnitř nich skupiny a malé kraje s výčtem obcí.
Texty jsou česky, jména krajů, skupin a sídel polsky; legenda přidává česká jména krajů v závorce.

Spuštění z kořene projektu:  .venv/bin/python -I mapy/polsko/skripty/koncepty.py
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "skripty"))
import katalog
from koncept_prehledny import prehledna
from koncepty_spolecne import WEB, nacti

MAPA = katalog.mapa_skriptu(__file__)
ZDROJE = ("Podkladová data: hranice gmin a obrębů – Państwowy Rejestr Granic, řeky, jezera, moře a sídla s počty obyvatel – Baza Danych "
          "Obiektów Ogólnogeograficznych, GUGiK, 2026 (upraveno: výběr, spojení, zjednodušení) · okolí Polska: mapová data z OpenStreetMap, "
          "licence ODbL, openstreetmap.org/copyright · historické správní hranice: Atlas Fontium, Instytut Historii PAN (CC BY 4.0, "
          "upraveno) · reliéf: produced using Copernicus WorldDEM-30 © DLR e.V. 2010-2014 and © Airbus Defence and Space GmbH 2014-2018 "
          "provided under COPERNICUS by the European Union and ESA; all rights reserved. Organizace odpovědné za program Copernicus "
          "nenesou odpovědnost za jakékoli užití Copernicus WorldDEM-30. · Mapa © 2026 Etnomapy Kosárky.cz, licence CC BY 4.0. Odkazy "
          f"na licence a odvozená data z OpenStreetMap: {WEB}/#licence")
POZN = (f"Verze {MAPA.VERZE} · vlastní členění podle národopisné literatury. Hranice velkých krajů jsou přibližné: vedou po dnešních gminách "
        "podle historických správních hranic. Skupiny uvnitř krajů jsou vyznačené jen tam, kde pramen vyjmenovává nebo vymezuje jejich obce. "
        "Stav kolem roku 1900, u šrafovaných krajů před výměnou obyvatel ve 40. letech 20. století.")
NAZVY = {"Ziemia chełmińska i dobrzyńska": "Ziemia\nchełmińska\ni dobrzyńska", "Sieradzkie i Łęczyckie": "Sieradzkie\ni Łęczyckie",
         "Podlasie i Suwalszczyzna": "Podlasie i\nSuwalszczyzna", "Ziemia przemyska i sanocka": "Ziemia\nprzemyska\ni sanocka",
         "Górny Śląsk i Opolszczyzna": "Górny Śląsk\ni Opolszczyzna", "Śląsk Cieszyński": "Śląsk\nCieszyński",
         "Dawne Prusy Wschodnie": "Dawne Prusy\nWschodnie", "Żuławy i Gdańsk": "Żuławy\ni Gdańsk", "Pomorze Zachodnie": "Pomorze\nZachodnie",
         "Łemkowie, Bojkowie, Rusini": "", "Góralszczyzna": ""}      # popsané jsou jednotlivé skupiny
REKY = [("Wisła", 0.25), ("Wisła", 0.62), ("Odra", 0.35), ("Odra", 0.75), ("Warta", 0.45), ("Warta", 0.8), ("Bug", 0.6), ("Narew", 0.4),
        ("San", 0.6), ("Noteć", 0.6), ("Pilica", 0.6), ("Wieprz", 0.5), ("Bóbr", 0.5), ("Nysa Kłodzka", 0.6), ("Brda", 0.4),
        ("Drwęca", 0.5), ("Prosna", 0.5), ("Biebrza", 0.5), ("Łyna", 0.6)]


def main():
    prehledna(nacti(MAPA, 300), "koncept_A_prehledna", (-12000, 0), 2500000, MAPA.BARVY, "POLSKO",
              "národopisné kraje a skupiny kolem roku 1900", POZN, ZDROJE, MAPA.LEGENDA, sloupcu=1, mesto_od=60000, panel=108,
              vysvetlivky=[("podoblast", "skupiny a malé kraje s vyjmenovanými\nnebo vymezenými obcemi"),
                           ("prechod", "přechodné pásmo nebo obce, které prameny\nřadí ke dvěma sousedům"),
                           ("srafa", "stav před rokem 1945, v Karpatech do roku 1947: původní\nobyvatelé pak většinou odešli nebo byli vysídleni")],
              cislovane=["Lachy Sądeckie", "Górale od Łącka", "Górale nadpopradzcy", "Górale pienińscy", "Rusini od Szlachtowej"],
              nazvy=NAZVY, posuny={"Ziemia przemyska i sanocka": (1000, -2500)}, reky=REKY, km=(0, 25, 50, 100), okolni_mesto_od=100000,
              legenda_nazvy={r: r if r == cz else f"{r} ({cz})" for r, cz in MAPA.CESKY.items()})


if __name__ == "__main__":
    main()
