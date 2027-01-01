#!/usr/bin/env python3
"""Podoba mapy Maďarska (A3, PNG + PDF + SVG): střední národopisné regiony, uvnitř nich pojmenované skupiny a malé kraje.
Texty jsou maďarsky.

Spuštění z kořene projektu:  .venv/bin/python -I mapy/madarsko/skripty/koncepty.py
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "skripty"))
import katalog
from koncept_prehledny import prehledna
from koncepty_spolecne import WEB, nacti

MAPA = katalog.mapa_skriptu(__file__)
ZDROJE = ("Térképi alapadatok: községhatárok, folyók, települések és utak – térképadatok: OpenStreetMap, ODbL licenc, openstreetmap.org/copyright · "
          "a települések népességszáma (Forrás: KSH – Magyarország helységnévtára 2026, CC BY 4.0 licenc) · domborzat: produced using Copernicus "
          "WorldDEM-30 © DLR e.V. 2010-2014 and © Airbus Defence and Space GmbH 2014-2018 provided under COPERNICUS by the European "
          "Union and ESA; all rights reserved. A Copernicus programért felelős szervezetek a Copernicus WorldDEM-30 semmilyen "
          "felhasználásáért nem vállalnak felelősséget. · Térkép © 2026–2027 Etnomapy Kosárky.cz, CC BY 4.0 licenc. Hivatkozások a licencekre "
          f"és az OpenStreetMapből származtatott adatok: {WEB}/#licence")
POZN = ("2027. januári kiadás · a középrégiók Borsos Balázs nyomán (Magyarország Nemzeti Atlasza – Állam és nemzet, 2024), "
        "azokon belül csoportok és kistájak a Magyar Néprajzi Lexikon és helyi településjegyzékek alapján. 1900 körüli állapot; "
        "a mai községhatárokat követő határok hozzávetőlegesek.")
NAZVY = {"Kisalföld és Nyugat-Dunántúl": "Kisalföld és\nNyugat-Dunántúl", "Közép- és Kelet-Dunántúl": "Közép- és\nKelet-Dunántúl",
         "Észak-alföldi peremvidék": "Észak-alföldi\nperemvidék", "Nyugat- és Közép-Felföld": "Nyugat- és\nKözép-Felföld",
         "Jászság és Közép-Tisza mente": "Jászság és\nKözép-Tisza mente", "Kiskunság és Duna mente": "Kiskunság\nés Duna mente",
         "Nagykunság, Hajdúság és Körösök vidéke": "Nagykunság,\nHajdúság és\nKörösök vidéke", "Nyírség és környéke": "Nyírség\nés környéke",
         "Szatmár és Bereg": "Szatmár\nés Bereg"}
REKY = [("Duna", 0.25), ("Duna", 0.62), ("Tisza", 0.3), ("Tisza", 0.7), ("Dráva", 0.5), ("Rába", 0.5), ("Zagyva", 0.5), ("Sajó", 0.5, "doma"),
        ("Hernád", 0.5), ("Körös", 0.5), ("Berettyó", 0.5, "doma"), ("Maros", 0.5, "doma"), ("Zala", 0.5), ("Sió", 0.5), ("Kapos", 0.5), ("Ipoly", 0.5)]


def main():
    prehledna(nacti(MAPA, 70), "koncept_A_prehledna", (0, -3000), 1400000, MAPA.BARVY, "MAGYARORSZÁG",
              "néprajzi régiók: " + " · ".join(MAPA.VELKE), POZN, ZDROJE, MAPA.LEGENDA, sloupcu=4, mesto_od=30000,
              vysvetlivky=[("podoblast", "településjegyzékkel dokumentált\nnéprajzi csoportok és kistájak")],
              nazvy=NAZVY, reky=REKY, popis_meritka="A3-as méretben nyomtatva", okolni_mesto_od=100000, velke=MAPA.VELKE)


if __name__ == "__main__":
    main()
