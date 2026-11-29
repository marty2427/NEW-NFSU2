class_name CarModel
extends Node3D
## Nacte 3D model auta (.glb) podle data/modely_aut.cfg a pripravi ho pro hru:
## kola na otocnych uzlech, materialy (lak, skla, svetla), svetlomety a dily pro demolici.
## Souradnice vystupu: predek auta smeruje k -Z, zem je v y = 0.

const CONFIG_PATH := "res://data/modely_aut.cfg"
## Materialy pojmenovane jako predvolba (modely z dilny, tools/dilna) dostanou predvolbu samy.
const PRESETS := ["lak", "zadni_svetlo", "predni_svetlo", "chrom", "cerny_lesk", "cerny_mat", "sedy", "sklo",
	"svetlo_kryt", "svetlo_vnitrek", "blinkr", "mlhovka", "interier", "kov", "guma", "disk", "disk_tmavy", "zrcatko", "odrazka"]
## Kola z dilny: uzly s temito nazvy (poradi PL, PP, ZL, ZP)
const WHEEL_NODES := ["kolo_pl", "kolo_pp", "kolo_zl", "kolo_zp"]

var car_id := ""
## Otocne uzly kol (natoceni + odpruzeni), poradi: PL, PP, ZL, ZP
var wheels: Array[Node3D] = []
## Uzly, ktere se toci s kolem
var wheel_spins: Array[Node3D] = []
## Stred kola v klidu (souradnice auta)
var wheel_rest: Array[Vector3] = []
var wheel_radius := 0.33
## Dily pro demolici: nazev -> uzel
var parts := {}
## Obrys karoserie bez kol (souradnice auta)
var body_aabb := AABB(Vector3(-0.9, 0.2, -2.3), Vector3(1.8, 1.2, 4.6))
var paint: StandardMaterial3D
var tail_mat: StandardMaterial3D
var head_mat: StandardMaterial3D
var beams: Array[SpotLight3D] = []
var underglow: OmniLight3D

static var _shared := {}
## Vyrizle site kol (pocita se jen jednou pro kazde auto): "auto|uzel" -> {body, wheels}
static var _cut_cache := {}


static func build(id: String, is_player: bool, color := Color(0.1, 0.3, 0.8)) -> CarModel:
	var m := CarModel.new()
	m.name = "Vzhled"
	m.car_id = id
	m._build(is_player, color)
	return m


static func has_model(id: String) -> bool:
	var cfg := ConfigFile.new()
	# auto bez souboru modelu (napr. testovaci model, ktery neni v gitu) se nenabizi
	return cfg.load(CONFIG_PATH) == OK and cfg.has_section(id) and ResourceLoader.exists(cfg.get_value(id, "soubor", ""))


func _build(is_player: bool, color: Color) -> void:
	var cfg := ConfigFile.new()
	if cfg.load(CONFIG_PATH) != OK or not cfg.has_section(car_id):
		push_error("Model auta '%s' neni v %s" % [car_id, CONFIG_PATH])
		return
	var c := func(key: String, def: Variant) -> Variant: return cfg.get_value(car_id, key, def)

	var packed := load(c.call("soubor", "")) as PackedScene
	if packed == null:
		push_error("Nelze nacist model auta '%s'" % car_id)
		return
	var scale_f: float = c.call("meritko", 1.0)
	var holder := Node3D.new()
	holder.name = "Model"
	holder.transform = Transform3D(Basis(Vector3.UP, deg_to_rad(c.call("otoceni", 0.0))).scaled(Vector3.ONE * scale_f), Vector3.ZERO)
	add_child(holder)
	var scene := packed.instantiate()
	holder.add_child(scene)

	for n in c.call("skryt", []):
		var node := _find(scene, n)
		if node:
			node.get_parent().remove_child(node)
			node.free()

	# Opravy modelu: zavrit otevrene dvere/kapotu apod.
	var xforms: Dictionary = c.call("transformace", {})
	for n in xforms:
		var node := _find(scene, n) as Node3D
		if node:
			node.transform = xforms[n]
	for n in c.call("reset_deti", []):
		var node := _find(scene, n)
		if node:
			for child in node.get_children():
				if child is Node3D:
					(child as Node3D).transform = Transform3D.IDENTITY

	wheel_radius = float(c.call("polomer_kola", 0.33)) * scale_f
	_setup_wheels(scene, holder, c)
	# Zem do y = 0
	var ground := wheel_rest[0].y - wheel_radius if not wheel_rest.is_empty() else 0.0
	holder.position.y -= ground
	for i in wheels.size():
		wheels[i].position.y -= ground
		wheel_rest[i].y -= ground
	# Model, ktery neni vycentrovany: stred mezi koly do x = 0, z = 0
	if c.call("vycentrovat", false) and wheel_rest.size() >= 4:
		var mid := Vector3.ZERO
		for w in wheel_rest:
			mid += w / wheel_rest.size()
		mid.y = 0.0
		holder.position -= mid
		for i in wheels.size():
			wheels[i].position -= mid
			wheel_rest[i] -= mid

	_setup_materials(scene, c, color)
	_setup_lights(holder, c, is_player)
	var part_map: Dictionary = c.call("dily", {})
	if part_map.is_empty():
		# model z dilny: dily jsou uzly pojmenovane podle klice (kapota, dvere_lp, ...)
		for key in CarDamage.PART_KEYS:
			if _find(scene, key):
				part_map[key] = key
	for key in part_map:
		var value: Variant = part_map[key]
		if value is Array:
			# Dil slozeny z vice uzlu se stejnym rodicem -> spojit pod jeden uzel
			var group: Node3D = null
			for nm in value:
				var node := _find(scene, nm) as Node3D
				if node == null:
					continue
				if group == null:
					group = Node3D.new()
					group.name = "Dil_" + key
					node.get_parent().add_child(group)
				if node.get_parent() == group.get_parent():
					node.owner = null
					node.get_parent().remove_child(node)
					group.add_child(node)
			if group:
				parts[key] = group
		else:
			var node := _find(scene, value)
			if node:
				parts[key] = node
	body_aabb = _aabb_of(holder, wheels)


## Najde uzel podle jmena (porovnava i s nahrazenymi znaky, jak je importer meni).
func _find(root: Node, wanted: String) -> Node:
	var w := wanted.replace(".", "_").replace(":", "_")
	if String(root.name) == w or String(root.name) == wanted:
		return root
	for child in root.get_children():
		var r := _find(child, wanted)
		if r:
			return r
	return null


## Transformace uzlu vuci predkovi (funguje i mimo strom sceny).
static func xform_to(node: Node, ancestor: Node) -> Transform3D:
	var t := Transform3D.IDENTITY
	var n := node
	while n != null and n != ancestor:
		if n is Node3D:
			t = (n as Node3D).transform * t
		n = n.get_parent()
	return t


func _aabb_of(root: Node, exclude: Array) -> AABB:
	var result := AABB()
	var first := true
	for mi in root.find_children("*", "MeshInstance3D", true, false):
		var skip := false
		for e in exclude:
			if e == mi or (e as Node).is_ancestor_of(mi):
				skip = true
				break
		var m := mi as MeshInstance3D
		if skip or m.mesh == null:
			continue
		var a := _mesh_aabb(m.mesh, xform_to(m, self))
		result = a if first else result.merge(a)
		first = false
	return result


## Obrys site v danych souradnicich. U natocenych dilu se pocita presne z vrcholu
## (otoceny obrys by byl zbytecne velky a auto by melo spatnou kolizi).
static func _mesh_aabb(mesh: Mesh, xf: Transform3D) -> AABB:
	var b := xf.basis.orthonormalized()
	var aligned := true
	for col in [b.x, b.y, b.z]:
		var v: Vector3 = (col as Vector3).abs()
		if maxf(v.x, maxf(v.y, v.z)) < 0.999:
			aligned = false
	if aligned:
		return xf * mesh.get_aabb()
	var lo := Vector3(INF, INF, INF)
	var hi := -lo
	for s in mesh.get_surface_count():
		var verts: PackedVector3Array = mesh.surface_get_arrays(s)[Mesh.ARRAY_VERTEX]
		for v in verts:
			var p := xf * v
			lo = lo.min(p)
			hi = hi.max(p)
	if lo.x == INF:
		return xf * mesh.get_aabb()
	return AABB(lo, hi - lo)


func _setup_wheels(scene: Node, holder: Node3D, c: Callable) -> void:
	var to_car := holder.transform
	var template_name: String = c.call("kolo_sablona", "")
	if c.call("kola_vyrezat", []).size() > 0:
		_cut_wheels(scene, holder, c)
	elif template_name != "":
		var template := _find(scene, template_name) as Node3D
		if template == null:
			push_error("Sablona kola nenalezena")
			return
		template.owner = null
		template.get_parent().remove_child(template)
		template.transform = Transform3D.IDENTITY
		var disk_plus_x: bool = c.call("kolo_sablona_disk_k_plus_x", true)
		var positions: Array = c.call("kola_pozice", [])
		for i in positions.size():
			var car_pos: Vector3 = to_car * (positions[i] as Vector3)
			_make_pivot(i, car_pos)
			var copy := template.duplicate() as Node3D
			# Disk musi smerovat ven z auta
			var flip := (car_pos.x < 0.0) == disk_plus_x
			copy.transform = Transform3D(Basis(Vector3.UP, PI if flip else 0.0).scaled(Vector3.ONE * to_car.basis.get_scale().x), Vector3.ZERO)
			wheel_spins[i].add_child(copy)
		template.free()
	else:
		var groups: Array = c.call("kola_uzly", [])
		if groups.is_empty() and WHEEL_NODES.all(func(n): return _find(scene, n) != null):
			groups = WHEEL_NODES.map(func(n): return [n])
		var non_spin: Array = c.call("kolo_nerotuje", ["Cal"])
		for i in groups.size():
			var nodes: Array[Node3D] = []
			for nm in groups[i]:
				var n := _find(scene, nm) as Node3D
				if n:
					nodes.append(n)
			# Pneumatika = nejvetsi dil kola; podle ni se urci stred a osa otaceni
			var tire: MeshInstance3D = null
			var best := -1.0
			for n in nodes:
				for mi in ([n] + n.find_children("*", "MeshInstance3D", true, false)):
					if mi is MeshInstance3D and (mi as MeshInstance3D).mesh:
						var vol := (xform_to(mi, self) * (mi as MeshInstance3D).mesh.get_aabb()).get_volume()
						if vol > best:
							best = vol
							tire = mi
			if tire == null:
				continue
			var txf := xform_to(tire, self)
			var laabb := tire.mesh.get_aabb()
			var center := txf * laabb.get_center()
			var sz := laabb.size
			var axis_local := Vector3.RIGHT if (sz.x <= sz.y and sz.x <= sz.z) else (Vector3.UP if sz.y <= sz.z else Vector3.BACK)
			var axle := (txf.basis * axis_local).normalized()
			if axle.x < 0.0:
				axle = -axle
			var yv := (Vector3.UP - axle * axle.dot(Vector3.UP)).normalized()
			var spin_basis := Basis(axle, yv, axle.cross(yv).normalized())
			var pivot := _make_pivot(i, center)
			wheel_spins[i].transform = Transform3D(spin_basis, Vector3.ZERO)
			var spin_xf := Transform3D(spin_basis, center)
			# Dily, ktere se netoci (brzdove trmeny), patri na otocny uzel kola, ne na rotaci
			var fixed: Array[Node3D] = []
			for n in nodes:
				for d in ([n] + n.find_children("*", "Node3D", true, false)):
					for key in non_spin:
						if String(d.name).begins_with(key) and not fixed.any(func(f): return f.is_ancestor_of(d)):
							fixed.append(d)
			var fixed_xf := {}
			for d in fixed:
				fixed_xf[d] = xform_to(d, self)
			for n in nodes:
				var xf := xform_to(n, self)
				n.owner = null
				n.get_parent().remove_child(n)
				wheel_spins[i].add_child(n)
				n.transform = spin_xf.affine_inverse() * xf
			for d in fixed:
				d.owner = null
				d.get_parent().remove_child(d)
				pivot.add_child(d)
				d.transform = Transform3D(Basis(), center).affine_inverse() * (fixed_xf[d] as Transform3D)


## Kola, ktera jsou v modelu slita s jinymi dily (vsechna kola v jedne siti, nebo kola soucasti karoserie):
## sit se rozlozi na souvisle kusy a kusy, ktere se cele vejdou do valce kola, se presunou na otocny uzel kola.
## Klice: kola_vyrezat = cast nazvu uzlu se siti, kola_pozice = stredy kol (souradnice modelu),
## polomer_kola, kolo_polosirka = polovina sirky kola podel osy X (souradnice modelu).
func _cut_wheels(scene: Node, holder: Node3D, c: Callable) -> void:
	var to_car := holder.transform
	var positions: Array = c.call("kola_pozice", [])
	var radius: float = c.call("polomer_kola", 0.33)
	var half_w: float = c.call("kolo_polosirka", radius * 0.6)
	var axle := (to_car.basis * Vector3.RIGHT).normalized()
	if axle.x < 0.0:
		axle = -axle
	var spin_basis := Basis(axle, Vector3.UP, axle.cross(Vector3.UP).normalized())
	var spin_xf: Array[Transform3D] = []
	for i in positions.size():
		var center: Vector3 = to_car * (positions[i] as Vector3)
		_make_pivot(i, center)
		wheel_spins[i].transform = Transform3D(spin_basis, Vector3.ZERO)
		spin_xf.append(Transform3D(spin_basis, center))
	var patterns: Array = c.call("kola_vyrezat", [])
	for node in scene.find_children("*", "MeshInstance3D", true, false):
		var mi := node as MeshInstance3D
		if mi.mesh == null:
			continue
		var path := _ancestor_names(mi)
		var match_ := false
		for pat in patterns:
			if path.contains(String(pat)):
				match_ = true
		if not match_:
			continue
		var key := "%s|%s" % [car_id, path]
		if not _cut_cache.has(key):
			_cut_cache[key] = _split_mesh(mi.mesh, xform_to(mi, scene), positions, radius, half_w)
		var res: Dictionary = _cut_cache[key]
		var to_self := xform_to(mi, self)
		for i in mini(positions.size(), 4):
			var wm: ArrayMesh = res.wheels[i]
			if wm == null:
				continue
			var part := MeshInstance3D.new()
			part.name = "%s_kolo%d" % [mi.name, i]
			part.mesh = wm
			wheel_spins[i].add_child(part)
			part.transform = spin_xf[i].affine_inverse() * to_self
		var body_mesh: ArrayMesh = res.body
		mi.mesh = body_mesh if body_mesh.get_surface_count() > 0 else null


## Rozdeli sit na karoserii a kola. xf = poloha site v souradnicich modelu.
static func _split_mesh(mesh: Mesh, xf: Transform3D, positions: Array, radius: float, half_w: float) -> Dictionary:
	var body := ArrayMesh.new()
	var wheel_meshes: Array = [null, null, null, null]
	var lim := radius * 1.06
	for s in mesh.get_surface_count():
		var arrays := mesh.surface_get_arrays(s)
		var verts: PackedVector3Array = arrays[Mesh.ARRAY_VERTEX]
		var idx: PackedInt32Array = arrays[Mesh.ARRAY_INDEX] if arrays[Mesh.ARRAY_INDEX] != null else PackedInt32Array()
		if idx.is_empty():
			idx.resize(verts.size())
			for i in verts.size():
				idx[i] = i
		var n := verts.size()
		var pts := PackedVector3Array()
		pts.resize(n)
		var lo := Vector3(INF, INF, INF)
		var hi := -lo
		for i in n:
			pts[i] = xf * verts[i]
			lo = lo.min(pts[i])
			hi = hi.max(pts[i])
		# Souvisle kusy: vrcholy spojene trojuhelnikem nebo stejnou polohou (sevy textur)
		var parent := PackedInt32Array()
		parent.resize(n)
		for i in n:
			parent[i] = i
		var snap := maxf((hi - lo).length() * 2e-6, 1e-7)
		var seen := {}
		for i in n:
			var k := Vector3i((pts[i] / snap).round())
			if seen.has(k):
				_union(parent, i, seen[k])
			else:
				seen[k] = i
		for t in range(0, idx.size(), 3):
			_union(parent, idx[t], idx[t + 1])
			_union(parent, idx[t], idx[t + 2])
		var c_lo := {}
		var c_hi := {}
		for i in n:
			var r := _root(parent, i)
			if c_lo.has(r):
				c_lo[r] = (c_lo[r] as Vector3).min(pts[i])
				c_hi[r] = (c_hi[r] as Vector3).max(pts[i])
			else:
				c_lo[r] = pts[i]
				c_hi[r] = pts[i]
		var owner_of := {}
		for r in c_lo:
			var a: Vector3 = c_lo[r]
			var b: Vector3 = c_hi[r]
			owner_of[r] = -1
			for w in mini(positions.size(), 4):
				var p: Vector3 = positions[w]
				if a.x >= p.x - half_w and b.x <= p.x + half_w and a.y >= p.y - lim and b.y <= p.y + lim and a.z >= p.z - lim and b.z <= p.z + lim:
					owner_of[r] = w
					break
		var lists: Array = [PackedInt32Array(), PackedInt32Array(), PackedInt32Array(), PackedInt32Array(), PackedInt32Array()]
		for t in range(0, idx.size(), 3):
			var w: int = owner_of[_root(parent, idx[t])]
			var l: PackedInt32Array = lists[w + 1]
			l.append(idx[t])
			l.append(idx[t + 1])
			l.append(idx[t + 2])
			lists[w + 1] = l
		var mat := mesh.surface_get_material(s)
		for w in 5:
			var l: PackedInt32Array = lists[w]
			if l.is_empty():
				continue
			var arr := arrays.duplicate()
			arr[Mesh.ARRAY_INDEX] = l
			# doplnkova data (kosti, vlastni kanaly) nejsou potreba a vyzadovala by zvlastni format
			for k in [Mesh.ARRAY_CUSTOM0, Mesh.ARRAY_CUSTOM1, Mesh.ARRAY_CUSTOM2, Mesh.ARRAY_CUSTOM3, Mesh.ARRAY_BONES, Mesh.ARRAY_WEIGHTS]:
				arr[k] = null
			var target: ArrayMesh = body
			if w > 0:
				if wheel_meshes[w - 1] == null:
					wheel_meshes[w - 1] = ArrayMesh.new()
				target = wheel_meshes[w - 1]
			target.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES, arr)
			target.surface_set_material(target.get_surface_count() - 1, mat)
	return {"body": body, "wheels": wheel_meshes}


static func _root(parent: PackedInt32Array, i: int) -> int:
	var r := i
	while parent[r] != r:
		r = parent[r]
	while parent[i] != r:
		var nxt := parent[i]
		parent[i] = r
		i = nxt
	return r


static func _union(parent: PackedInt32Array, a: int, b: int) -> void:
	var ra := _root(parent, a)
	var rb := _root(parent, b)
	if ra != rb:
		parent[ra] = rb


func _make_pivot(i: int, pos: Vector3) -> Node3D:
	var pivot := Node3D.new()
	pivot.name = "Kolo%d" % i
	add_child(pivot)
	pivot.position = pos
	var spin := Node3D.new()
	spin.name = "Rotace"
	pivot.add_child(spin)
	wheels.append(pivot)
	wheel_spins.append(spin)
	wheel_rest.append(pos)
	return pivot


# ---------------------------------------------------------------------
#  Materialy
# ---------------------------------------------------------------------

func _setup_materials(scene: Node, c: Callable, color: Color) -> void:
	paint = _paint_material(color)
	tail_mat = _std(Color(1.0, 0.04, 0.05), 0.0, 0.3)
	tail_mat.emission_enabled = true
	tail_mat.emission = Color(1.0, 0.03, 0.04)
	tail_mat.emission_energy_multiplier = 2.0
	head_mat = _std(Color(1, 1, 1), 0.0, 0.2)
	head_mat.emission_enabled = true
	head_mat.emission = Color(1.0, 0.97, 0.9)
	head_mat.emission_energy_multiplier = 8.0

	var paint_names: Array = c.call("lak", [])
	var mat_map: Dictionary = c.call("materialy", {})
	var node_map: Dictionary = c.call("uzly_materialy", {})
	for mi in find_children("*", "MeshInstance3D", true, false):
		var m := mi as MeshInstance3D
		if m.mesh == null:
			continue
		var path := _ancestor_names(m)
		for s in m.mesh.get_surface_count():
			var mat := m.mesh.surface_get_material(s)
			var mname := mat.resource_name if mat else ""
			var preset := ""
			if mname in PRESETS:
				preset = mname
			if mname in paint_names:
				preset = "lak"
			if mat_map.has(mname):
				preset = mat_map[mname]
			for key in node_map:
				var bits: PackedStringArray = String(key).split("|")
				if bits.size() == 2 and path.contains(bits[0]) and (bits[1] == "*" or bits[1] == mname):
					preset = node_map[key]
			if preset != "" and preset != "puvodni":
				m.set_surface_override_material(s, _preset(preset))


func _ancestor_names(n: Node) -> String:
	var s := ""
	while n != null and n != self:
		s += String(n.name) + "/"
		n = n.get_parent()
	return s


func _preset(name_: String) -> Material:
	match name_:
		"lak":
			return paint
		"zadni_svetlo":
			return tail_mat
		"predni_svetlo":
			return head_mat
	if _shared.has(name_):
		return _shared[name_]
	var m: StandardMaterial3D
	match name_:
		"chrom":
			m = _std(Color(0.9, 0.9, 0.92), 1.0, 0.1)
		"cerny_lesk":
			m = _std(Color(0.015, 0.015, 0.017), 0.2, 0.18)
		"cerny_mat":
			m = _std(Color(0.02, 0.02, 0.022), 0.0, 0.75)
		"sedy":
			m = _std(Color(0.09, 0.09, 0.1), 0.3, 0.5)
		"sklo":
			m = _std(Color(0.03, 0.04, 0.05, 0.72), 0.2, 0.02)
			m.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA_DEPTH_PRE_PASS
			m.metallic_specular = 0.8
		"svetlo_kryt":
			m = _std(Color(0.9, 0.95, 1.0, 0.12), 0.0, 0.0)
			m.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA
			m.metallic_specular = 1.0
		"svetlo_vnitrek":
			m = _std(Color(0.8, 0.8, 0.82), 1.0, 0.15)
		"blinkr":
			m = _std(Color(1.0, 0.55, 0.05), 0.0, 0.3)
			m.emission_enabled = true
			m.emission = Color(1.0, 0.5, 0.05)
			m.emission_energy_multiplier = 0.6
		"mlhovka":
			m = _std(Color(0.9, 0.95, 1.0), 0.0, 0.2)
			m.emission_enabled = true
			m.emission = Color(0.9, 0.95, 1.0)
			m.emission_energy_multiplier = 1.5
		"interier":
			m = _std(Color(0.05, 0.05, 0.055), 0.0, 0.8)
		"kov":
			m = _std(Color(0.22, 0.22, 0.24), 0.8, 0.45)
		"guma":
			m = _std(Color(0.03, 0.03, 0.032), 0.0, 0.9)
		"disk":
			m = _std(Color(0.75, 0.76, 0.78), 1.0, 0.22)
		"disk_tmavy":
			m = _std(Color(0.12, 0.12, 0.13), 0.9, 0.35)
		"zrcatko":
			m = _std(Color(0.95, 0.95, 0.95), 1.0, 0.02)
		"odrazka":
			m = _std(Color(0.6, 0.02, 0.02), 0.2, 0.2)
		_:
			push_warning("Neznama predvolba materialu: " + name_)
			m = _std(Color(1, 0, 1), 0.0, 0.5)
	_shared[name_] = m
	return m


static func _std(color: Color, metallic: float, roughness: float) -> StandardMaterial3D:
	var m := StandardMaterial3D.new()
	m.albedo_color = color
	m.metallic = metallic
	m.roughness = roughness
	return m


static func _paint_material(color: Color) -> StandardMaterial3D:
	var m := StandardMaterial3D.new()
	m.albedo_color = color
	m.metallic = 0.35
	m.roughness = 0.3
	m.metallic_specular = 0.6
	m.clearcoat_enabled = true
	m.clearcoat = 1.0
	m.clearcoat_roughness = 0.04
	return m


# ---------------------------------------------------------------------
#  Svetla
# ---------------------------------------------------------------------

func _setup_lights(holder: Node3D, c: Callable, is_player: bool) -> void:
	var lights_node := Node3D.new()
	lights_node.name = "Svetla"
	add_child(lights_node)
	var positions: Array = c.call("svetla_predni", [])
	var i := 0
	for p in positions:
		var spot := SpotLight3D.new()
		spot.name = "Reflektor%d" % i
		spot.light_color = Color(1.0, 0.96, 0.88)
		spot.light_energy = 12.0
		spot.spot_range = 55.0
		spot.spot_angle = 32.0
		spot.spot_attenuation = 0.8
		spot.light_volumetric_fog_energy = 0.4
		spot.shadow_enabled = is_player and i == 0
		spot.position = holder.transform * (p as Vector3) + Vector3(0, 0, -0.05)
		spot.rotation_degrees = Vector3(-5, 0, 0)
		lights_node.add_child(spot)
		beams.append(spot)
		i += 1
	underglow = OmniLight3D.new()
	underglow.name = "Podsviceni"
	underglow.light_color = Color(0.2, 0.6, 1.0)
	underglow.light_energy = 1.6
	underglow.omni_range = 3.2
	underglow.omni_attenuation = 1.5
	underglow.position = Vector3(0, 0.12, 0)
	underglow.visible = false
	lights_node.add_child(underglow)
	if is_player:
		# Jemne "studiove" svetlo nad autem hrace - auto je videt i v tmavych mistech
		var key := OmniLight3D.new()
		key.name = "SvetloNadAutem"
		key.light_color = Color(0.85, 0.9, 1.0)
		key.light_energy = 1.4
		key.light_specular = 0.7
		key.omni_range = 7.5
		key.omni_attenuation = 1.2
		key.position = Vector3(0, 3.2, 0.6)
		lights_node.add_child(key)
