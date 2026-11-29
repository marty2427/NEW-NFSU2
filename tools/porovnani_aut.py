#!/usr/bin/env python3
"""Slozi snimky dvou (nebo vice) aut z testu demolice vedle sebe (sloupce v poradi slozek).

Snimky se nejdriv vyfoti:
  godot --path . -- --demotest=skyline --detail --noc --shots=SLOZKA_A
  godot --path . -- --demotest=skyline_tripo --detail --noc --shots=SLOZKA_B
Pak:
  python3 tools/porovnani_aut.py SLOZKA_A SLOZKA_B [SLOZKA_C ...] vystup.png [--nazvy "Stazeny model,Tripo"] [--sirka 760]
Snimky se paruji podle nazvu souboru; chybi-li na jedne strane, zustane pole sede.
Potrebuje: Pillow
"""
import os
import sys
from PIL import Image, ImageDraw, ImageFont

KOREN = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PISMO = os.path.join(KOREN, "assets", "fonts", "Oxanium.ttf")

POPISKY = {
    "34_predek": "3/4 zepředu",
    "34_zad": "3/4 zezadu",
    "bok": "bok",
    "predek": "předek",
    "shora": "shora",
    "detail_svetlo": "detail: světlomet",
    "detail_kolo": "detail: kolo",
    "interier": "interiér oknem",
    "pl": "zepředu zleva",
    "pz": "zezadu zprava",
}
FAZE = {"0_nove": "nové", "3_naraz3": "po 3 nárazech", "6_naraz6": "po 6 nárazech",
        "9_naraz9": "po 9 nárazech", "9_vybuch": "po výbuchu"}


def popisek(nazev: str) -> str:
    zaklad = nazev[:-4]
    for faze, text in FAZE.items():
        if zaklad.startswith(faze + "_"):
            pohled = zaklad[len(faze) + 1:]
            return f"{text} – {POPISKY.get(pohled, pohled)}"
    return zaklad


def main() -> None:
    args = sys.argv[1:]
    nazvy = ["A", "B", "C", "D"]
    sirka = 760
    if "--nazvy" in args:
        i = args.index("--nazvy")
        nazvy = args[i + 1].split(",")
        del args[i:i + 2]
    if "--sirka" in args:
        i = args.index("--sirka")
        sirka = int(args[i + 1])
        del args[i:i + 2]
    if len(args) < 3:
        print(__doc__)
        sys.exit(1)
    *slozky, vystup = args
    soubory = sorted(set(f for d in slozky if os.path.isdir(d)
                         for f in os.listdir(d) if f.endswith(".png")))
    if not soubory:
        print("Zadne snimky.")
        sys.exit(1)
    # vyska podle prvniho nalezeneho snimku
    ukazka = next(Image.open(os.path.join(d, f)) for f in soubory for d in slozky
                  if os.path.isfile(os.path.join(d, f)))
    vyska = round(ukazka.height * sirka / ukazka.width)
    radek, hlavicka, mezera = 34, 56, 8
    n = len(slozky)
    sirka_celkem = n * sirka + (n + 1) * mezera
    vyska_celkem = hlavicka + len(soubory) * (radek + vyska + mezera) + mezera
    platno = Image.new("RGB", (sirka_celkem, vyska_celkem), (18, 18, 24))
    kresli = ImageDraw.Draw(platno)
    pismo_velke = ImageFont.truetype(PISMO, 30)
    pismo = ImageFont.truetype(PISMO, 22)
    for k, nazev in enumerate(nazvy[:n]):
        kresli.text((mezera + k * (sirka + mezera) + 10, 12), nazev, font=pismo_velke, fill=(120, 220, 255))
    y = hlavicka
    for f in soubory:
        kresli.text((mezera + 10, y + 4), popisek(f), font=pismo, fill=(230, 230, 230))
        y += radek
        for k, d in enumerate(slozky):
            x = mezera + k * (sirka + mezera)
            cesta = os.path.join(d, f)
            if os.path.isfile(cesta):
                platno.paste(Image.open(cesta).convert("RGB").resize((sirka, vyska), Image.LANCZOS), (x, y))
            else:
                kresli.rectangle([x, y, x + sirka, y + vyska], fill=(60, 60, 66))
                kresli.text((x + 20, y + 20), "chybí", font=pismo, fill=(200, 200, 200))
        y += vyska + mezera
    platno.save(vystup)
    print(f"Ulozeno: {vystup} ({len(soubory)} radku)")


if __name__ == "__main__":
    main()
