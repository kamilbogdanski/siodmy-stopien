extends Node
# Składa sceny wnętrz i postaci z danych. Uruchamiane raz, przy przygotowaniu projektu.
func v(a: Array) -> Vector3: return Vector3(a[0], a[1], a[2])
func dm(a: Array, y := 0.0) -> Vector3: return Vector3(a[0] * 0.1, (a[2] if a.size() > 2 else y) * 0.1, -a[1] * 0.1)
func js(p: String) -> Variant: return JSON.parse_string(FileAccess.get_file_as_string(p))
func dodaj(r: Node, k: Node, n: String, w: Node) -> Node:
	k.name = n; r.add_child(k); k.owner = w; return k
func mat(sh: String, d := {}) -> ShaderMaterial:
	var m := ShaderMaterial.new(); m.shader = load("res://grafika/shadery/%s.gdshader" % sh)
	for k in d: m.set_shader_parameter(k, d[k])
	return m
func zapisz(n: Node, p: String) -> void:
	var s := PackedScene.new(); var e := s.pack(n); assert(e == OK); e = ResourceSaver.save(s, p); print(p, " ", error_string(e)); n.free()
var czesc: PackedStringArray
func _ready() -> void:
	czesc = OS.get_cmdline_user_args().slice(1)
	if czesc.has("wnetrza"): wnetrza()
	if czesc.has("postacie"): postacie()
	get_tree().quit()
func wnetrza() -> void:
	var H: Dictionary = js("/root/w/narz/pokoje.json")
	var pos_sh := load("res://grafika/shadery/poswiata.gdshader")
	for id in H:
		var d: Dictionary = js("/tmp/pk/%s.json" % id); var h: Dictionary = H[id]
		if czesc.size() > 1 and not czesc.has(id): continue
		var K := "res://scenografia/%s/" % id
		var f := FileAccess.open("/tmp/pk/%s.raw" % id, FileAccess.READ); var ile := f.get_32()
		var F := f.get_buffer(ile * 32).to_float32_array(); var vp := PackedVector3Array(); var vn := PackedVector3Array(); var vu := PackedVector2Array(); vp.resize(ile); vn.resize(ile); vu.resize(ile)
		for i in ile:
			var j: int = i - i % 3 + [0, 2, 1][i % 3]  # Godot liczy przód trójkąta odwrotnie niż glTF
			vp[i] = Vector3(F[j * 3], F[j * 3 + 1], F[j * 3 + 2]); vn[i] = Vector3(F[ile * 3 + j * 3], F[ile * 3 + j * 3 + 1], F[ile * 3 + j * 3 + 2]); vu[i] = Vector2(F[ile * 6 + j * 2], F[ile * 6 + j * 2 + 1])
		var ar := []; ar.resize(Mesh.ARRAY_MAX); ar[Mesh.ARRAY_VERTEX] = vp; ar[Mesh.ARRAY_NORMAL] = vn; ar[Mesh.ARRAY_TEX_UV] = vu
		var me := ArrayMesh.new(); me.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES, ar)
		ResourceSaver.save(me, K + "bryla.res", ResourceSaver.FLAG_COMPRESS); me = load(K + "bryla.res")
		var ks: ConcavePolygonShape3D = me.create_trimesh_shape(); ks.backface_collision = true
		ResourceSaver.save(ks, K + "kolizja.res", ResourceSaver.FLAG_COMPRESS); ks = load(K + "kolizja.res")
		var s := Siatka.new(); var n: Dictionary = d.siatka; s.x0 = n.x; s.y0 = n.y; s.w = n.w; s.h = n.h
		var z := PackedFloat32Array(); for q in n.z: z.append(-1.0 if q < 0 else q * 0.1)
		s.wysokosci = z; ResourceSaver.save(s, K + "siatka.res", ResourceSaver.FLAG_COMPRESS); s = load(K + "siatka.res")
		var r := Node3D.new(); r.name = id.capitalize(); r.set_script(load("res://silnik/wnetrze.gd"))
		r.srodek = v(d.srodek); r.rozmiar = Vector2(d.szer, d.wys); if id == "schody":
			var bi: Array[Dictionary] = [{os = "z", znak = -1.0, od = 0.58, krok = 0.16, n = 10, dol = 0.0, wys = 0.17, bok = Vector2(-3.0, -1.68)},
				{os = "x", znak = 1.0, od = -1.41, krok = 0.175, n = 14, dol = 1.7, wys = 1.7 / 14, bok = Vector2(-3.6, -2.3)}]
			r.biegi = bi
		r.siatka = s; r.deszcz = d.deszcz
		var az := PI / 4; var el := deg_to_rad(38)
		var V := Vector3(sin(az) * cos(el), sin(el), cos(az) * cos(el)); var B := Basis(Vector3(cos(az), 0, -sin(az)), V.cross(Vector3(cos(az), 0, -sin(az))), V)
		var t := MeshInstance3D.new(); var qm := QuadMesh.new(); qm.size = r.rozmiar; t.mesh = qm; t.basis = B; t.position = r.srodek - V * 40.0
		t.material_override = mat("tlo", {tlo = load(K + "tlo.webp"), energia = load(K + "energia.webp")}); t.cast_shadow = 0; dodaj(r, t, "Tlo", r)
		var b := MeshInstance3D.new(); b.mesh = me; b.material_override = mat("wnetrze", {tlo = load(K + "tlo.webp"), kolor = load(K + "kolor.webp"), energia = load(K + "energia.webp"), normalne = load(K + "normalne.webp"), ma_normalne = load(K + "normalne.webp").get_width() > 8}); b.layers = 1; dodaj(r, b, "Bryla", r)
		var c := StaticBody3D.new(); dodaj(r, c, "Kolizja", r); var cs := CollisionShape3D.new(); cs.shape = ks; dodaj(c, cs, "Ksztalt", r)
		var L := dodaj(r, Node3D.new(), "Swiatla", r); var i := 0
		for l in d.swiatla:
			i += 1; var o := OmniLight3D.new(); o.position = v(l); o.light_color = Color(l[3]); o.light_energy = l[4] * 0.00085; o.omni_range = snappedf(clampf(3.5 + 5.5 * sqrt(o.light_energy), 5.0, 16.0), 0.1); o.omni_attenuation = 2.0
			o.shadow_enabled = true; o.light_size = 0.22; o.shadow_bias = 0.04; o.shadow_normal_bias = 1.0; o.shadow_blur = 1.4; o.shadow_caster_mask = 2 | 4; o.light_specular = 0.5; dodaj(L, o, "Lampa%d" % i, r)
		var P := dodaj(r, Node3D.new(), "Poswiaty", r); i = 0
		for l in d.poswiaty:
			i += 1; var o := MeshInstance3D.new(); var k: float = 2.6 + minf(3.0, l[4] / 2500.0); var m := QuadMesh.new(); m.size = Vector2(1, 1); o.mesh = m; var sm := ShaderMaterial.new(); sm.shader = pos_sh; sm.render_priority = 4; o.material_override = sm
			o.position = v(l); o.scale = Vector3(k * 1.6, k, 1); o.cast_shadow = 0; o.set_instance_shader_parameter("barwa", Color(l[3])); o.set_instance_shader_parameter("sila", 0.05); dodaj(P, o, "Poswiata%d" % i, r)
		var W := dodaj(r, Node3D.new(), "Wejscia", r); var E: Dictionary = h.from.duplicate(); E["poczatek"] = h.start
		for k in E:
			var m := Marker3D.new(); m.position = Vector3(E[k][0] * .1, 0, -E[k][1] * .1); m.position.y = maxf(0, s.wysokosc(m.position)); m.rotation.y = E[k][2]; dodaj(W, m, k, r)
		var U := dodaj(r, Node3D.new(), "Punkty", r)
		for q in h.hots:
			var m := Marker3D.new(); m.set_script(load("res://silnik/punkt.gd")); m.position = dm(q.p); m.podpis = q.l; m.stan_przy = dm(q.at, maxf(0, q.p[2] - 10)); m.przejscie = q.to; m.ukryty = bool(q.hid); m.gizmo_extents = 0.2; dodaj(U, m, q.id.get_slice("_", 1) if "_" in q.id else q.id, r)
		var OS_ := dodaj(r, Node3D.new(), "Osoby", r)
		for k in h.osoby:
			var q: Dictionary = h.osoby[k]; var m := Marker3D.new(); m.position = dm([q.x, q.y, q.get("z", 0.0)])
			if not q.has("z"): m.position.y = maxf(0.0, s.wysokosc(m.position))
			m.rotation.y = q.r; m.gizmo_extents = 0.4
			if q.has("at"): m.set_meta("stan_przy", dm(q.at))
			dodaj(OS_, m, k, r)
		if d.deszcz:
			var o := GPUParticles3D.new(); o.amount = 700; o.lifetime = 0.55; o.preprocess = 1.0; o.position = Vector3(0, 6.0, -0.2); o.visibility_aabb = AABB(Vector3(-8, -8, -6), Vector3(16, 12, 12))
			var pm := ParticleProcessMaterial.new(); pm.emission_shape = ParticleProcessMaterial.EMISSION_SHAPE_BOX; pm.emission_box_extents = Vector3(6.5, 0.1, 4.0); pm.direction = Vector3(0.08, -1, 0.03); pm.spread = 0.5; pm.initial_velocity_min = 11; pm.initial_velocity_max = 15; pm.gravity = Vector3.ZERO; o.process_material = pm
			var m := QuadMesh.new(); m.size = Vector2(0.012, 0.34); o.draw_pass_1 = m; o.material_override = mat("deszcz"); o.transform_align = GPUParticles3D.TRANSFORM_ALIGN_Z_BILLBOARD_Y_TO_VELOCITY; o.cast_shadow = 0; dodaj(r, o, "Deszcz", r)
		zapisz(r, K + id + ".tscn")
func postacie() -> void:
	var D := {tomasz = "m", nadia = "f", marek = "m", lena = "f", bruno = "m", halski = "m", wera = "f", kania = "m"}
	for id in D:
		var r := Node3D.new(); r.name = id.capitalize(); r.set_script(load("res://silnik/postac.gd")); r.id = id
		if D[id] == "f": r.dlugosc_kroku = 1.582; r.czas_kroku = 1.033
		var m: Node3D = load("res://postacie/%s/model.glb" % id).instantiate(); dodaj(r, m, "Model", r)
		var ap: AnimationPlayer = m.find_child("AnimationPlayer", true, false); var sk: Skeleton3D = m.find_children("*", "Skeleton3D", true, false)[0]
		if id == "tomasz": print(m.get_path_to(sk), " ", ap.get_animation_list(), " ", ap.get_animation("latarka").get_track_count())
		var c: MeshInstance3D = m.find_children("*", "MeshInstance3D", true, false)[0]
		r.set_editable_instance(m, true)
		c.material_override = mat("postac", {kolor = load("res://postacie/%s/kolor.webp" % id), faktura = load("res://postacie/%s/faktura.webp" % id)})
		c.layers = 4 if id == "tomasz" else 2; c.extra_cull_margin = 0.5
		var gl := SkeletonModifier3D.new(); gl.set_script(load("res://silnik/glowa.gd")); sk.add_child(gl); gl.name = "Glowa"; gl.owner = r
		if id == "tomasz":
			var sto := SkeletonModifier3D.new(); sto.set_script(load("res://silnik/stopy.gd")); sk.add_child(sto); sto.name = "Stopy"; sto.owner = r
		# drzewo animacji
		var t := AnimationNodeBlendTree.new()
		var kl := func(n: String) -> void:
			var a := AnimationNodeAnimation.new(); a.animation = n; t.add_node("k_" + n, a, Vector2(-900, t.get_node_list().size() * 130))
		for n in ["stoi", "mowi", "idzie", "latarka", "siedzi", "pcha", "spada", "lezy"]:
			if ap.has_animation(n): kl.call(n)
		var bl := AnimationNodeBlend2.new(); t.add_node("mowa", bl, Vector2(-600, 0)); t.connect_node("mowa", 0, "k_stoi"); t.connect_node("mowa", 1, "k_mowi")
		t.add_node("tempo", AnimationNodeTimeScale.new(), Vector2(-600, 200)); t.connect_node("tempo", 0, "k_idzie")
		t.add_node("chod", AnimationNodeBlend2.new(), Vector2(-400, 50)); t.connect_node("chod", 0, "mowa"); t.connect_node("chod", 1, "tempo")
		var ost := "chod"
		if ap.has_animation("latarka"):
			var re := AnimationNodeBlend2.new(); re.filter_enabled = true; var A := ap.get_animation("latarka")
			var rx := RegEx.create_from_string("^R (Clavicle|UpperArm|Forearm|Hand|Finger)")
			for i in A.get_track_count():
				var p := A.track_get_path(i)
				if rx.search(String(p.get_concatenated_subnames())): re.set_filter_path(p, true)
			t.add_node("reka", re, Vector2(-200, 100)); t.connect_node("reka", 0, "chod"); t.connect_node("reka", 1, "k_latarka"); ost = "reka"
		var tr := AnimationNodeTransition.new(); tr.xfade_time = 0.25; var pz: Array = ["stoi"]
		for n in ["siedzi", "pcha", "spada", "lezy"]:
			if ap.has_animation(n): pz.append(n)
		tr.input_count = pz.size()
		for i in pz.size(): tr.set_input_name(i, pz[i])
		t.add_node("poza", tr, Vector2(50, 100)); t.connect_node("poza", 0, ost)
		for i in range(1, pz.size()): t.connect_node("poza", i, "k_" + pz[i])
		t.connect_node("output", 0, "poza"); t.set_node_position("output", Vector2(280, 100))
		var at := AnimationTree.new(); at.tree_root = t; dodaj(r, at, "Ruch", r); at.anim_player = at.get_path_to(ap); at.root_node = at.get_path_to(ap.get_node(ap.root_node)); at.active = false
		if id == "tomasz":
			var ba := BoneAttachment3D.new(); ba.bone_name = "R Hand"; sk.add_child(ba); ba.name = "Dlon"; ba.owner = r
			var l := Node3D.new(); l.position = Vector3(0.5987, 0.2166, -0.2684) * 0.1; l.quaternion = Quaternion(0.28716, 0.09589, -0.7733, -0.5571).normalized(); ba.add_child(l); l.name = "Lampa"; l.owner = r
			for w in [["Trzonek", Color("17161a"), .017, .17, -.045, 0], ["Obudowa", Color("2c2a2e"), .028, .042, -.14, 0], ["Wylot", Color("fff0c8"), .022, .005, -.162, 1]]:
				var o := MeshInstance3D.new(); var cy := CylinderMesh.new(); cy.top_radius = w[2] * .86; cy.bottom_radius = w[2]; cy.height = w[3]; o.mesh = cy; var sm := StandardMaterial3D.new(); sm.albedo_color = w[1]; sm.shading_mode = 0; if w[5]: sm.emission_enabled = true; sm.emission = w[1]; sm.emission_energy_multiplier = 3
				o.material_override = sm; o.position.y = w[4]; o.cast_shadow = 0; l.add_child(o); o.name = w[0]; o.owner = r
		var pl := MeshInstance3D.new(); var q := QuadMesh.new(); q.size = Vector2(1.05, .9); q.orientation = PlaneMesh.FACE_Y; pl.mesh = q; pl.position.y = .03; pl.cast_shadow = 0; pl.material_override = mat("plama"); dodaj(r, pl, "Plama", r)
		zapisz(r, "res://postacie/%s/%s.tscn" % [id, id])
