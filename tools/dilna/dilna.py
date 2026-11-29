"""DILNA - pripravi stazeny 3D model auta pro demolici (spousti se v Blenderu, bez okna).

  blender -b --python tools/dilna/dilna.py -- tools/dilna/auta/skyline.json [--nahled SLOZKA]

Co udela (podle nastaveni auta v JSON):
  1. nacte puvodni .glb, srovna ho: metry, predek +Z, levy bok +X, zem y = 0, stred mezi koly v x = z = 0,
  2. z karoserie vyrizne dily (kapota, kufr, dvere, narazniky, blatniky, zrcatka ...) "vyplnenim" od stredu dilu:
     plocha se siri pres sousedni trojuhelniky a zastavi se na spare (otevrena hrana), na ostre hrane nebo
     na hranici krabice dilu; k dilu se priberou i samostatne kousky uvnitr krabice (klika, spoiler ...),
  3. plechum da tloustku (vnejsi strana lak, karoserie zevnitr tmave oblozeni),
  4. kola rozdeli na 4 samostatna (kolo_pl, kolo_pp, kolo_zl, kolo_zp),
  5. skla rozdeli na okna; okna ve dverich patri ke dverim (odpadnou s nimi),
  6. pod kapotu postavi jednoduchy motorovy prostor (vana, blok motoru, chladic, tlumicove veze ...),
  7. materialy prejmenuje na predvolby hry (lak, sklo, interier, ...), takze hra je pozna sama,
  8. ulozi nove .glb (puvodni soubor zustava beze zmeny).
Souradnice v JSON jsou v metrech v souradnicich auta: x = doleva +, y = nahoru, z = dopredu +.
Blender ma osy jinak: Blender (X, Y, Z) = auto (x, -z, y).
"""
import bpy
import bmesh
import json
import math
import os
import sys
from collections import defaultdict
from mathutils import Matrix, Vector

KOREN = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def b2a(v):
    return Vector((v.x, v.z, -v.y))


def a2b(v):
    return Vector((v[0], -v[2], v[1]))


def log(*a):
    print("[DILNA]", *a, flush=True)


# ---------------------------------------------------------------------
#  Nacteni a srovnani modelu
# ---------------------------------------------------------------------

def nacti(cfg):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.gltf(filepath=os.path.join(KOREN, cfg["zdroj"]))
    # puvodni souradnice glTF -> souradnice auta: otoceni, posun (stred mezi koly, zem), meritko
    kp = [Vector(p) for p in cfg["kola_pozice"]]          # stredy kol v puvodnich souradnicich glTF
    stred = sum(kp, Vector()) / len(kp)
    zem = stred.y - cfg["polomer_kola"]
    s = cfg.get("meritko", 1.0)
    rot = Matrix.Rotation(math.radians(cfg.get("otoceni", 0.0)), 4, "Z")   # kolem svisle osy (Blender Z)
    posun = Matrix.Translation(-a2b((stred.x, zem, stred.z)))
    m = rot @ Matrix.Scale(s, 4) @ posun
    for o in list(bpy.data.objects):
        if o.type == "MESH":
            o.data.transform(o.matrix_world)
            o.parent = None
            o.matrix_world = Matrix.Identity(4)
            o.data.transform(m)
    for o in list(bpy.data.objects):
        if o.type != "MESH":
            bpy.data.objects.remove(o)
    return {"polomer": cfg["polomer_kola"] * s}


# ---------------------------------------------------------------------
#  Topologie podle polohy vrcholu (puvodni sit se nemeni, jen se cte)
# ---------------------------------------------------------------------

class Topo:
    def __init__(self, obj):
        me = obj.data
        self.obj = obj
        key = {}
        self.vk = []
        for v in me.vertices:
            k = (round(v.co.x / 2e-5), round(v.co.y / 2e-5), round(v.co.z / 2e-5))
            self.vk.append(key.setdefault(k, len(key)))
        self.center = [b2a(p.center) for p in me.polygons]
        self.normal = [b2a(p.normal) for p in me.polygons]
        self.area = [p.area for p in me.polygons]
        edges = defaultdict(list)
        for p in me.polygons:
            ks = [self.vk[i] for i in p.vertices]
            for a, b in zip(ks, ks[1:] + ks[:1]):
                if a != b:
                    edges[(min(a, b), max(a, b))].append(p.index)
        self.nb = defaultdict(list)       # sousedni plochy pres "zdravou" hranu (prave 2 plochy)
        for e, fs in edges.items():
            if len(fs) == 2:
                f, g = fs
                ang = math.degrees(self.normal[f].angle(self.normal[g], 0.0))
                self.nb[f].append((g, ang))
                self.nb[g].append((f, ang))
        # ostrovy (kusy spojene spolecnym vrcholem)
        par = list(range(len(key)))

        def find(x):
            while par[x] != x:
                par[x] = par[par[x]]
                x = par[x]
            return x
        for p in me.polygons:
            ks = [self.vk[i] for i in p.vertices]
            for k in ks[1:]:
                a, b = find(ks[0]), find(k)
                if a != b:
                    par[b] = a
        self.island = [find(self.vk[p.vertices[0]]) for p in me.polygons]


def v_krabici(c, box, okraj=0.0):
    """box = [[min], [max]] nebo seznam takovych krabic (plocha patri dilu, kdyz je aspon v jedne)."""
    if isinstance(box[0][0], list):
        return any(v_krabici(c, b, okraj) for b in box)
    return all(box[0][i] - okraj <= c[i] <= box[1][i] + okraj for i in range(3))


def zrcadlo_box(box):
    if isinstance(box[0][0], list):
        return [zrcadlo_box(b) for b in box]
    lo, hi = box
    return [[-hi[0], lo[1], lo[2]], [-lo[0], hi[1], hi[2]]]


def zrcadlo(d):
    """Dil pro levou stranu -> pravou (x -> -x, nazev _l -> _p, _lp -> _pp ...)."""
    n = dict(d)
    nm = d["nazev"]
    n["nazev"] = nm[:-2] + "_p" if nm.endswith("_l") else nm[:-3] + "_p" + nm[-1] if nm[-3:-1] == "_l" else nm + "_p"
    if "seed" in d:
        n["seed"] = [[-s[0], s[1], s[2]] for s in d["seed"]]
    n["box"] = zrcadlo_box(d["box"])
    if "okno_box" in d:
        n["okno_box"] = zrcadlo_box(d["okno_box"])
    return n


def vyber_dil(t, d, obsazeno):
    """Plochy dilu: vyplneni od seminek + samostatne ostrovy uvnitr krabice."""
    box = d["box"]
    uhel = d.get("max_uhel", 50.0)
    vysledek = set()
    for s in d.get("seed", []):
        sv = Vector(s)
        best, bd = -1, 1e9
        for i, c in enumerate(t.center):
            if i in obsazeno or not v_krabici(c, box):
                continue
            dd = (c - sv).length
            if dd < bd:
                best, bd = i, dd
        if best < 0 or bd > 0.25:
            log("  VAROVANI: seminko %s dilu %s nenaslo plochu (nejblize %.2f m)" % (s, d["nazev"], bd))
            continue
        fronta = [best]
        vysledek.add(best)
        while fronta:
            f = fronta.pop()
            for g, ang in t.nb[f]:
                if g in vysledek or g in obsazeno or ang > uhel or not v_krabici(t.center[g], box):
                    continue
                vysledek.add(g)
                fronta.append(g)
    if d.get("ostrovy", True):
        # samostatne kousky (klika, spoiler, zrcatko ...) cele uvnitr krabice
        po_ostrovech = defaultdict(list)
        for i, isl in enumerate(t.island):
            po_ostrovech[isl].append(i)
        nejvetsi = max(len(v) for v in po_ostrovech.values())
        for isl, fs in po_ostrovech.items():
            if len(fs) == nejvetsi:
                continue
            if all(f not in obsazeno and v_krabici(t.center[f], box, 0.01) for f in fs):
                vysledek.update(fs)
    return vysledek


def oddel(obj, faces, nazev):
    """Vyrizne plochy (indexy) z objektu do noveho objektu (zachova UV, normaly, materialy)."""
    bpy.ops.object.mode_set(mode="OBJECT") if bpy.context.object and bpy.context.object.mode != "OBJECT" else None
    for o in bpy.context.selected_objects:
        o.select_set(False)
    bpy.context.view_layer.objects.active = obj
    obj.select_set(True)
    bpy.ops.object.mode_set(mode="EDIT")
    bpy.ops.mesh.select_mode(type="FACE")
    bm = bmesh.from_edit_mesh(obj.data)
    bm.faces.ensure_lookup_table()
    for f in bm.faces:
        f.select_set(False)
    for i in faces:
        bm.faces[i].select_set(True)
    bm.select_flush_mode()
    bmesh.update_edit_mesh(obj.data)
    bpy.ops.mesh.separate(type="SELECTED")
    bpy.ops.object.mode_set(mode="OBJECT")
    novy = [o for o in bpy.context.selected_objects if o != obj][0]
    novy.name = nazev
    novy.data.name = nazev
    return novy


def oddel_skupiny(obj, prirazeni):
    """prirazeni: index plochy -> nazev noveho objektu. Indexy se pri oddelovani meni, proto se skupina
    ulozi do atributu ploch a po kazdem oddeleni se cte znovu. Vrati {nazev: objekt}."""
    nazvy = sorted(set(prirazeni.values()))
    a = obj.data.attributes.new("_skupina", "INT", "FACE")
    for i, nm in prirazeni.items():
        a.data[i].value = nazvy.index(nm) + 1
    vysledek = {}
    for k, nm in enumerate(nazvy):
        a = obj.data.attributes["_skupina"]
        fs = [i for i in range(len(obj.data.polygons)) if a.data[i].value == k + 1]
        if fs:
            vysledek[nm] = oddel(obj, fs, nm)
    for o in [obj] + list(vysledek.values()):
        if "_skupina" in o.data.attributes:
            o.data.attributes.remove(o.data.attributes["_skupina"])
    return vysledek


# ---------------------------------------------------------------------
#  Materialy, tloustka, kola, skla, motor
# ---------------------------------------------------------------------

def material(nazev, barva, kov=0.0, drsnost=0.6):
    m = bpy.data.materials.get(nazev) or bpy.data.materials.new(nazev)
    m.use_nodes = True
    b = m.node_tree.nodes.get("Principled BSDF")
    b.inputs["Base Color"].default_value = (*barva, 1.0)
    b.inputs["Metallic"].default_value = kov
    b.inputs["Roughness"].default_value = drsnost
    return m


def tloustka(obj, sila, vnitrni_material=None):
    """Plech s tloustkou. Vnejsi plocha zustane presne puvodni (i s puvodnimi normalami - jinak se
    zmeni stinovani, napr. pod klikou se objevi skryta prohlubeh). Ke kopii se prida Solidify dovnitr,
    z kopie se nechaji jen vnitrni strana a lem a pripoji se k originalu.
    Tloustku dostane jen nejvetsi souvisly kus (plech), ne drobne kousky (klika, spoiler, blinkr).
    vnitrni_material: material vnitrni strany (jinak stejny jako venku)."""
    if sila <= 0:
        return
    kusy = rozdel_na_ostrovy(obj)
    hlavni = set(kusy[0][0])
    kopie = obj.copy()
    kopie.data = obj.data.copy()
    bpy.context.scene.collection.objects.link(kopie)
    if len(kusy) > 1:
        # z kopie pryc drobne kousky
        bm = bmesh.new()
        bm.from_mesh(kopie.data)
        bm.faces.ensure_lookup_table()
        bmesh.ops.delete(bm, geom=[f for f in bm.faces if f.index not in hlavni], context="FACES")
        bm.to_mesh(kopie.data)
        bm.free()
    n = len(kopie.data.materials)
    puvodni = list(kopie.data.materials)
    for m in puvodni:                                  # sloty n..2n-1 = vnitrni strana
        kopie.data.materials.append(vnitrni_material or m)
    for m in puvodni:                                  # sloty 2n..3n-1 = lem
        kopie.data.materials.append(m)
    mod = kopie.modifiers.new("tloustka", "SOLIDIFY")
    mod.thickness = sila
    mod.offset = -1.0
    mod.use_even_offset = False
    mod.thickness_clamp = 1.0               # na ostrych hranach a drobnych plochach nepreleti
    mod.use_thickness_angle_clamp = True
    mod.use_rim = True
    mod.material_offset = n
    mod.material_offset_rim = 2 * n
    bpy.context.view_layer.objects.active = kopie
    bpy.ops.object.modifier_apply(modifier=mod.name)
    # z kopie smazat vnejsi plochy (sloty 0..n-1) - ty ma original
    bm = bmesh.new()
    bm.from_mesh(kopie.data)
    bmesh.ops.delete(bm, geom=[f for f in bm.faces if f.material_index < n], context="FACES")
    bm.to_mesh(kopie.data)
    bm.free()
    nazev = obj.name
    for o in bpy.context.selected_objects:
        o.select_set(False)
    obj.select_set(True)
    kopie.select_set(True)
    bpy.context.view_layer.objects.active = obj
    bpy.ops.object.join()
    obj.name = nazev
    bpy.ops.object.material_slot_remove_unused()


def rozdel_na_ostrovy(obj):
    t = Topo(obj)
    po = defaultdict(list)
    for i, isl in enumerate(t.island):
        po[isl].append(i)
    kusy = []
    for fs in sorted(po.values(), key=len, reverse=True):
        stred = sum((t.center[f] * t.area[f] for f in fs), Vector()) / max(sum(t.area[f] for f in fs), 1e-9)
        kusy.append((fs, stred))
    return kusy


def kola(cfg, nazvy_kol):
    """Kola (vsechna v jednom nebo vice objektech) -> 4 objekty kolo_pl/pp/zl/zp podle ctvrtiny auta."""
    skupiny = {"kolo_pl": [], "kolo_pp": [], "kolo_zl": [], "kolo_zp": []}
    for nm in nazvy_kol:
        obj = bpy.data.objects[nm]
        t = Topo(obj)
        prirazeni = {i: ("kolo_p" if c.z > 0 else "kolo_z") + ("l" if c.x > 0 else "p") + "_" + nm for i, c in enumerate(t.center)}
        for jm, o in oddel_skupiny(obj, prirazeni).items():
            skupiny[jm.split("_" + nm)[0]].append(o)
        bpy.data.objects.remove(obj)
    for k, objs in skupiny.items():
        if not objs:
            continue
        bpy.ops.object.select_all(action="DESELECT")
        for o in objs:
            o.select_set(True)
        bpy.context.view_layer.objects.active = objs[0]
        if len(objs) > 1:
            bpy.ops.object.join()
        o = bpy.context.view_layer.objects.active
        o.name = k
        o.data.name = k


def motorovy_prostor(cfg, kapota):
    """Jednoduchy motor pod kapotou. Vse se drzi pod spodkem kapoty."""
    mm = cfg.get("motor", {})
    vs = [b2a(v.co) for v in kapota.data.vertices]
    zmin = min(v.z for v in vs)
    zmax = max(v.z for v in vs)
    xs = max(abs(v.x) for v in vs)

    def pod_kapotou(z0, z1, x0, x1):
        h = [v.y for v in vs if z0 - 0.05 <= v.z <= z1 + 0.05 and x0 - 0.05 <= v.x <= x1 + 0.05]
        return (min(h) if h else 0.6) - 0.05

    cerny = material("cerny_mat", (0.02, 0.02, 0.022), 0.0, 0.8)
    kov = material("kov", (0.55, 0.55, 0.58), 0.9, 0.35)
    kryt = material("motor_kryt", (0.55, 0.04, 0.03), 0.3, 0.3)
    lak = bpy.data.materials.get("lak") or kov
    bm = bmesh.new()
    mats = [cerny, kov, kryt, lak]

    def kvadr(x0, x1, y0, y1, z0, z1, mat, bez_vika=False):
        geom = bmesh.ops.create_cube(bm, size=1.0)
        vv = geom["verts"]
        for v in vv:
            a = Vector(((x0 + x1) / 2 + v.co.x * (x1 - x0), (y0 + y1) / 2 + v.co.z * (y1 - y0), (z0 + z1) / 2 - v.co.y * (z1 - z0)))
            v.co = a2b(a)
        fs = {f for v in vv for f in v.link_faces}
        for f in fs:
            f.material_index = mats.index(mat)
        if bez_vika:
            bm.normal_update()
            nahore = [f for f in fs if f.normal.z > 0.9]
            bmesh.ops.delete(bm, geom=nahore, context="FACES")
        return fs

    def valec(x, z, y0, y1, r, mat, seg=16):
        geom = bmesh.ops.create_cone(bm, cap_ends=True, segments=seg, radius1=r, radius2=r, depth=y1 - y0)
        for v in geom["verts"]:
            v.co = a2b((x + v.co.x, (y0 + y1) / 2 + v.co.z, z - v.co.y))
        for f in {f for v in geom["verts"] for f in v.link_faces}:
            f.material_index = mats.index(mat)

    z0 = zmin + mm.get("od_skla", 0.12)                  # zadni stena prostoru (prepazka)
    z1 = zmax - mm.get("od_predku", 0.22)                # predni stena (za naraznikem)
    sirka = min(xs, mm.get("polosirka", 0.66))
    dno = mm.get("dno", 0.32)
    # vana motoroveho prostoru (bez vika), steny tesne pod kapotou
    kvadr(-sirka, sirka, dno, pod_kapotou(z0, z1, -sirka, sirka) - 0.02, z0, z1, cerny, bez_vika=True)
    # blok motoru (radovy sestivalec podel auta), vika ventilu, sani, vzduchovy filtr, chladic, veze tlumicu, baterie
    bz0, bz1 = z0 + 0.12, z1 - 0.28
    vrch = min(pod_kapotou(bz0, bz1, -0.2, 0.2), dno + 0.42)
    kvadr(-0.17, 0.17, dno, vrch - 0.08, bz0, bz1, kov)
    kvadr(-0.13, 0.13, vrch - 0.08, vrch - 0.01, bz0 + 0.02, bz1 - 0.02, kryt)
    kvadr(0.17, 0.32, vrch - 0.2, vrch - 0.06, bz0 + 0.05, bz1 - 0.05, kov)
    valec(-0.38, z1 - 0.12, vrch - 0.2, vrch - 0.08, 0.11, cerny)
    kvadr(-sirka + 0.08, sirka - 0.08, dno + 0.02, pod_kapotou(z1 - 0.06, z1, -sirka, sirka) - 0.04, z1 - 0.06, z1 - 0.01, cerny)
    for sx in (-1, 1):
        x = sx * (sirka - 0.1)
        zv = z0 + 0.25
        valec(x, zv, dno + 0.05, pod_kapotou(zv - 0.1, zv + 0.1, x - 0.1, x + 0.1) - 0.02, 0.09, lak)
    kvadr(0.3, 0.52, dno + 0.05, min(dno + 0.25, pod_kapotou(z1 - 0.35, z1 - 0.12, 0.3, 0.52) - 0.02), z1 - 0.35, z1 - 0.12, cerny)
    # krycí plech mezi kapotou a čelním sklem (jinak je přes sklo vidět do motorového prostoru)
    zad = [v.y for v in vs if v.z < zmin + 0.06]
    vyska = (sum(zad) / len(zad) if zad else 0.8) - 0.03
    kvadr(-sirka, sirka, vyska - 0.01, vyska, zmin - mm.get("plech_pod_sklo", 0.12), zmin + 0.16, cerny)
    me = bpy.data.meshes.new("motor")
    bm.to_mesh(me)
    bm.free()
    for m in mats:
        me.materials.append(m)
    obj = bpy.data.objects.new("motor", me)
    bpy.context.scene.collection.objects.link(obj)
    return obj


# ---------------------------------------------------------------------
#  Nahled (barevne dily) a ulozeni
# ---------------------------------------------------------------------

def nahled(slozka, prefix):
    scn = bpy.context.scene
    scn.render.engine = "BLENDER_WORKBENCH"
    sh = scn.display.shading
    sh.light = "STUDIO"
    sh.color_type = "OBJECT"
    barvy = {"kapota": (0.9, 0.15, 0.1), "kufr": (1.0, 0.55, 0.0), "dvere": (0.15, 0.35, 1.0), "blatnik": (0.1, 0.8, 0.2),
             "naraznik": (1.0, 0.9, 0.1), "zrcatko": (0.9, 0.1, 0.9), "kolo": (0.12, 0.12, 0.12), "okn": (0.5, 0.9, 1.0),
             "motor": (0.5, 0.3, 0.15), "karoserie": (0.75, 0.75, 0.75)}
    for o in bpy.data.objects:
        nm = o.name if o.parent is None else o.parent.name
        o.color = (0.35, 0.35, 0.38, 1.0)
        for k, c in barvy.items():
            if nm.startswith(k) or o.name.startswith(k):
                o.color = (*c, 1.0)
    sh.show_cavity = True
    cam = bpy.data.objects.new("nahled_kamera", bpy.data.cameras.new("nahled_kamera"))
    scn.collection.objects.link(cam)
    scn.camera = cam
    pohledy = {
        "bok": ((10, 0, 0.65), (math.pi / 2, 0, math.pi / 2), 5.2, True),
        "shora": ((0, 0, 10), (0, 0, math.pi / 2), 5.2, True),
        "predek_34": ((5.5, -6.5, 3.2), None, 0, False),
        "zad_34": ((-5.5, 6.5, 3.2), None, 0, False),
    }
    for nm, (loc, rot, scale, ortho) in pohledy.items():
        cam.location = loc
        if rot:
            cam.rotation_euler = rot
        else:
            d = Vector((0, 0, 0.6)) - Vector(loc)
            cam.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()
        cam.data.type = "ORTHO" if ortho else "PERSP"
        cam.data.ortho_scale = scale
        cam.data.lens = 50
        scn.render.resolution_x, scn.render.resolution_y = 1600, 800
        scn.render.filepath = os.path.join(slozka, "%s_%s.png" % (prefix, nm))
        bpy.ops.render.render(write_still=True)
    bpy.data.objects.remove(cam)


def main():
    argv = sys.argv[sys.argv.index("--") + 1:]
    cfg = json.load(open(argv[0], encoding="utf-8"))
    slozka_nahledu = argv[argv.index("--nahled") + 1] if "--nahled" in argv else ""
    info = nacti(cfg)
    log("nacteno:", cfg["zdroj"])

    # materialy na predvolby hry
    for stary, novy in cfg.get("materialy", {}).items():
        m = bpy.data.materials.get(stary)
        if m:
            m.name = novy
    for nm in cfg.get("skryt", []):
        if nm in bpy.data.objects:
            bpy.data.objects.remove(bpy.data.objects[nm])

    # dily z karoserie
    telo = bpy.data.objects[cfg["karoserie"]]
    telo.name = "karoserie"
    telo.data.name = "karoserie"
    dily = []
    for d in cfg["dily"]:
        dily.append(d)
        if d.get("zrcadlit"):
            dily.append(zrcadlo(d))
    t = Topo(telo)
    obsazeno = set()
    vyber = {}
    for d in dily:
        fs = vyber_dil(t, d, obsazeno)
        obsazeno |= fs
        vyber[d["nazev"]] = fs
        log("dil %-16s %6d ploch" % (d["nazev"], len(fs)))
    prirazeni = {f: nm for nm, fs in vyber.items() for f in fs}
    objekty = oddel_skupiny(telo, prirazeni)

    # kola
    kola(cfg, cfg.get("kola", []))

    # skla -> okna; okna ve dverich patri ke dverim
    skupiny = {}
    if cfg.get("sklo"):
        sklo = bpy.data.objects[cfg["sklo"]]
        kusy = rozdel_na_ostrovy(sklo)
        prirazeni = {}
        for fs, stred in kusy:
            cil = None
            for d in dily:
                if "okno_box" in d and v_krabici(stred, d["okno_box"]):
                    cil = d["nazev"]
            if cil:
                for f in fs:
                    prirazeni[f] = "okno_" + cil
        for jm, o in oddel_skupiny(sklo, prirazeni).items():
            skupiny.setdefault(jm[5:], []).append(o)
        if len(sklo.data.polygons) == 0:
            bpy.data.objects.remove(sklo)
        else:
            sklo.name = "okna"

    # tloustka plechu
    lak = bpy.data.materials.get("lak")
    obklad = material("interier", (0.05, 0.05, 0.055), 0.0, 0.8)
    for nm, o in objekty.items():
        tloustka(o, cfg.get("tloustka_dilu", 0.008))
    if cfg.get("tloustka_karoserie", 0.0) > 0:
        tloustka(telo, cfg["tloustka_karoserie"], obklad)

    # motor pod kapotou
    if "kapota" in objekty and cfg.get("motor") is not None:
        motorovy_prostor(cfg, objekty["kapota"])

    # dily jako skupiny (prazdny uzel + dil + jeho okna) -> v Godotu jeden uzel s nazvem dilu
    for nm, o in objekty.items():
        if nm in skupiny:
            o.name = nm + "_plech"
            e = bpy.data.objects.new(nm, None)
            bpy.context.scene.collection.objects.link(e)
            o.parent = e
            for w in skupiny[nm]:
                w.parent = e

    for o in bpy.data.objects:
        if o.type == "MESH" and len(o.data.vertices):
            vs = [b2a(o.matrix_world @ v.co) for v in o.data.vertices]
            lo = [min(v[i] for v in vs) for i in range(3)]
            hi = [max(v[i] for v in vs) for i in range(3)]
            log("objekt %-20s %6d ploch  od (%5.2f %5.2f %5.2f) do (%5.2f %5.2f %5.2f)  %s" % (o.name, len(o.data.polygons), *lo, *hi,
                ", ".join(m.name for m in o.data.materials if m)))
        else:
            log("objekt %-20s (skupina)" % o.name)
    if slozka_nahledu:
        nahled(slozka_nahledu, cfg.get("id", "auto"))
    vystup = os.path.join(KOREN, cfg["vystup"])
    bpy.ops.export_scene.gltf(filepath=vystup, export_format="GLB", use_selection=False, export_apply=True, export_yup=True)
    log("ulozeno:", cfg["vystup"], "%.1f MB" % (os.path.getsize(vystup) / 1e6))


if __name__ == "__main__":
    main()
