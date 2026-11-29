#!/usr/bin/env python3
"""Nakresli spary a ostre hrany karoserie z hrany.json (vytvori tools/dilna/analyza.py).
  python3 tools/dilna/kresli_hrany.py hrany.json SLOZKA     (potrebuje Pillow)
Obrazky hrany_bok.png (levy bok) a hrany_shora.png, mrizka po 0,25 m, predek vlevo."""
import json
import os
import sys
from PIL import Image, ImageDraw

hrany = json.load(open(sys.argv[1]))
slozka = sys.argv[2]
for pohled in ("bok", "shora"):
    im = Image.new("RGB", (2000, 1000), (10, 10, 14))
    d = ImageDraw.Draw(im)
    for k in range(-10, 11):
        u = 1000 + k * 100
        d.line([(u, 0), (u, 1000)], fill=(30, 30, 40))
        d.text((u + 2, 4), "z %.2f" % (-k * 0.25), fill=(170, 170, 170))
    for k in range(-4, 5):
        v = 500 + k * 100
        d.line([(0, v), (2000, v)], fill=(30, 30, 40))
        d.text((4, v + 2), ("y %.2f" % (0.65 - k * 0.25)) if pohled == "bok" else ("x %.2f" % (-k * 0.25)), fill=(170, 170, 170))
    for a, b, c in hrany:
        if pohled == "bok" and (a[0] < 0.35 or b[0] < 0.35):
            continue
        if pohled == "shora" and (a[1] < 0.55 or b[1] < 0.55):
            continue
        if pohled == "bok":
            uv = [(1000 - p[2] * 400, 500 - (p[1] - 0.65) * 400) for p in (a, b)]
        else:
            uv = [(1000 - p[2] * 400, 500 - p[0] * 400) for p in (a, b)]
        d.line(uv, fill=tuple(c), width=1)
    im.save(os.path.join(slozka, "hrany_%s.png" % pohled))
print("[ANALYZA] obrazky:", slozka)
