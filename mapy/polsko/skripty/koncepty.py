#!/usr/bin/env python3
"""Podoba mapy Polska (A3, PNG + PDF + SVG): národopisné kraje, uvnitř nich skupiny a malé kraje s výčtem obcí.
Texty jsou polsky.

Spuštění z kořene projektu:  .venv/bin/python -I mapy/polsko/skripty/koncepty.py
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "skripty"))
import katalog
from koncept_prehledny import prehledna
from koncepty_spolecne import WEB, nacti

MAPA = katalog.mapa_skriptu(__file__)
ZDROJE = ("Dane źródłowe: granice gmin i obrębów – Państwowy Rejestr Granic, rzeki, jeziora, morze i miejscowości z liczbą mieszkańców – "
          "Baza Danych Obiektów Ogólnogeograficznych, GUGiK, 2026 (zmiany: wybór, scalenie, uproszczenie) · otoczenie Polski: dane mapowe "
          "z OpenStreetMap, licencja ODbL, openstreetmap.org/copyright · historyczne granice administracyjne: Atlas Fontium, Instytut "
          "Historii PAN (CC BY 4.0, ze zmianami) · rzeźba terenu: produced using Copernicus WorldDEM-30 © DLR e.V. 2010-2014 and © Airbus "
          "Defence and Space GmbH 2014-2018 provided under COPERNICUS by the European Union and ESA; all rights reserved. Organizacje "
          "odpowiedzialne za program Copernicus nie ponoszą odpowiedzialności za jakiekolwiek wykorzystanie Copernicus WorldDEM-30. · "
          "Mapa © 2026–2027 Etnomapy Kosárky.cz, licencja CC BY 4.0. Odnośniki do licencji i dane pochodne z OpenStreetMap: "
          f"{WEB}/#licence")
POZN = ("Wydanie ze stycznia 2027 · podział własny na podstawie literatury etnograficznej. Granice dużych regionów są przybliżone: biegną "
        "po granicach dzisiejszych gmin, według historycznych granic administracyjnych. Grupy wewnątrz regionów zaznaczono tylko tam, gdzie "
        "źródło wymienia ich miejscowości lub wyznacza ich zasięg. Stan z około 1900 roku, a w regionach zakreskowanych – sprzed wymiany "
        "ludności w latach 40. XX wieku.")
NAZVY = {"Ziemia chełmińska i dobrzyńska": "Ziemia\nchełmińska\ni dobrzyńska", "Sieradzkie i Łęczyckie": "Sieradzkie\ni Łęczyckie",
         "Podlasie i Suwalszczyzna": "Podlasie i\nSuwalszczyzna", "Ziemia przemyska i sanocka": "Ziemia\nprzemyska\ni sanocka",
         "Górny Śląsk i Opolszczyzna": "Górny Śląsk\ni Opolszczyzna", "Śląsk Cieszyński": "Śląsk\nCieszyński",
         "Dawne Prusy Wschodnie": "Dawne Prusy\nWschodnie", "Żuławy i Gdańsk": "Żuławy\ni Gdańsk", "Pomorze Zachodnie": "Pomorze\nZachodnie",
         "Łemkowie, Bojkowie, Rusini": "", "Góralszczyzna": ""}      # popsané jsou jednotlivé skupiny
REKY = [("Wisła", 0.25), ("Wisła", 0.62), ("Odra", 0.35), ("Odra", 0.75), ("Warta", 0.45), ("Warta", 0.8), ("Bug", 0.6), ("Narew", 0.4),
        ("San", 0.6), ("Noteć", 0.6), ("Pilica", 0.6), ("Wieprz", 0.5), ("Bóbr", 0.5), ("Nysa Kłodzka", 0.6), ("Brda", 0.4),
        ("Drwęca", 0.5), ("Prosna", 0.5), ("Biebrza", 0.5), ("Łyna", 0.6)]


def main():
    prehledna(nacti(MAPA, 300), "koncept_A_prehledna", (-12000, 0), 2500000, MAPA.BARVY, "POLSKA",
              "regiony i grupy etnograficzne około 1900 roku", POZN, ZDROJE, MAPA.LEGENDA, sloupcu=1, mesto_od=60000, panel=108,
              vysvetlivky=[("podoblast", "grupy i mniejsze regiony, których miejscowości\nlub zasięg podają źródła"),
                           ("prechod", "obszar przejściowy lub miejscowości, które źródła\nzaliczają do dwóch sąsiednich regionów"),
                           ("srafa", "stan sprzed 1945 r., w Karpatach sprzed 1947 r.: dawna ludność\nw większości wyjechała lub została wysiedlona")],
              cislovane=["Lachy Sądeckie", "Górale łąccy", "Górale nadpopradzcy", "Górale pienińscy", "Rusini Szlachtowscy"],
              nazvy=NAZVY, posuny={"Ziemia przemyska i sanocka": (1000, -2500)}, reky=REKY, km=(0, 25, 50, 100), okolni_mesto_od=100000,
              popis_meritka="przy wydruku w formacie A3")


if __name__ == "__main__":
    main()
