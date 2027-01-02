extends Node
## Zapisuje bryłę, kolizję i siatkę chodzenia z /tmp/pk (po wnetrze_wstaw.py). Nazwy wnętrz po znaku „--”.
func _ready() -> void:
	for n in OS.get_cmdline_user_args():
		if FileAccess.file_exists("/tmp/pk/%s.raw" % n):
			_wnetrze(n)
	get_tree().quit()


func _wnetrze(nazwa: String) -> void:
	var K := "res://scenografia/%s/" % nazwa; var d: Dictionary = JSON.parse_string(FileAccess.get_file_as_string("/tmp/pk/%s.json" % nazwa))
	var f := FileAccess.open("/tmp/pk/%s.raw" % nazwa, FileAccess.READ); var ile := f.get_32()
	var F := f.get_buffer(ile * 32).to_float32_array(); var vp := PackedVector3Array(); var vn := PackedVector3Array(); var vu := PackedVector2Array(); vp.resize(ile); vn.resize(ile); vu.resize(ile)
	for i in ile:
		var j: int = i - i % 3 + [0, 2, 1][i % 3]
		vp[i] = Vector3(F[j * 3], F[j * 3 + 1], F[j * 3 + 2]); vn[i] = Vector3(F[ile * 3 + j * 3], F[ile * 3 + j * 3 + 1], F[ile * 3 + j * 3 + 2]); vu[i] = Vector2(F[ile * 6 + j * 2], F[ile * 6 + j * 2 + 1])
	var ar := []; ar.resize(Mesh.ARRAY_MAX); ar[Mesh.ARRAY_VERTEX] = vp; ar[Mesh.ARRAY_NORMAL] = vn; ar[Mesh.ARRAY_TEX_UV] = vu
	var stara: ArrayMesh = load(K + "bryla.res"); print(nazwa, " stara ", stara.get_aabb(), " ", stara.surface_get_array_len(0))
	var me := ArrayMesh.new(); me.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES, ar); print("nowa ", me.get_aabb(), " ", ile)
	ResourceSaver.save(me, K + "bryla.res", ResourceSaver.FLAG_COMPRESS)
	var ks: ConcavePolygonShape3D = me.create_trimesh_shape(); ks.backface_collision = true; ResourceSaver.save(ks, K + "kolizja.res", ResourceSaver.FLAG_COMPRESS)
	var s: Siatka = load(K + "siatka.res"); var n: Dictionary = d.siatka; print("siatka ", s.x0, " ", s.y0, " ", s.w, " ", s.h, " -> ", n.x, " ", n.y, " ", n.w, " ", n.h)
	s = Siatka.new(); s.x0 = n.x; s.y0 = n.y; s.w = n.w; s.h = n.h; var z := PackedFloat32Array()
	for q in n.z: z.append(-1.0 if q < 0 else q * 0.1)
	s.wysokosci = z; ResourceSaver.save(s, K + "siatka.res", ResourceSaver.FLAG_COMPRESS)
