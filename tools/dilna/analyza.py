"""Rozbor modelu pred nastavenim dilny: vypise objekty (rozmery v souradnicich auta) a nakresli
spary a ostre hrany karoserie (bok a shora, mrizka po 0,25 m), podle kterych se nastavuji seed a box.

  blender -b --python tools/dilna/analyza.py -- tools/dilna/auta/skyline.json SLOZKA

Barvy na obrazcich: modra = otevrena hrana (spara mezi dily), zluta = ostra vypoukla hrana,
cervena = ostra drazka. Souradnice: x = doleva +, y = nahoru, z = dopredu + (na obrazku predek vlevo).
"""
import bpy
import bmesh
import json
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import dilna  # noqa: E402

argv = sys.argv[sys.argv.index("--") + 1:]
cfg = json.load(open(argv[0], encoding="utf-8"))
slozka = argv[1]
os.makedirs(slozka, exist_ok=True)
dilna.nacti(cfg)
for o in sorted(bpy.data.objects, key=lambda o: o.name):
    vs = [dilna.b2a(v.co) for v in o.data.vertices]
    lo = [min(v[i] for v in vs) for i in range(3)]
    hi = [max(v[i] for v in vs) for i in range(3)]
    print("[ANALYZA] %-14s %6d ploch  od (%5.2f %5.2f %5.2f) do (%5.2f %5.2f %5.2f)  %s" % (
        o.name, len(o.data.polygons), *lo, *hi, ", ".join(m.name for m in o.data.materials if m)))
telo = bpy.data.objects.get(cfg.get("karoserie", ""))
if telo is None:
    sys.exit(0)
bm = bmesh.new()
bm.from_mesh(telo.data)
bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5)
hrany = []
for e in bm.edges:
    a, b = dilna.b2a(e.verts[0].co), dilna.b2a(e.verts[1].co)
    if len(e.link_faces) != 2:
        hrany.append((a, b, (90, 90, 255)))
        continue
    ang = math.degrees(e.calc_face_angle(0.0))
    if ang > 25:
        silna = ang > 45
        if e.calc_face_angle_signed(0.0) < 0:
            hrany.append((a, b, (255, 40, 40) if silna else (120, 40, 40)))
        else:
            hrany.append((a, b, (255, 200, 0) if silna else (120, 100, 40)))
cesta = os.path.join(slozka, "hrany.json")
json.dump([[list(a), list(b), c] for a, b, c in hrany], open(cesta, "w"))
# obrazky kresli obycejny Python (Blender nema Pillow)
import subprocess  # noqa: E402
subprocess.run(["python3", os.path.join(os.path.dirname(os.path.abspath(__file__)), "kresli_hrany.py"), cesta, slozka])
