extends Node
## Czy detektyw omija inne osoby i dalej dochodzi do każdego punktu:
## godot --headless --path . testy/uruchom.tscn -- testy/omijanie.gd

func _ready() -> void:
	var zle := 0
	for n in DirAccess.get_directories_at("res://scenografia"):
		var plik := "res://scenografia/%s/%s.tscn" % [n, n]
		if not ResourceLoader.exists(plik):
			continue
		var w: Node = load(plik).instantiate()
		add_child(w)
		if not w is Wnetrze:
			w.queue_free()
			continue
		var s: Siatka = w.siatka
		for o: Marker3D in w.osoby.get_children():
			s.omijaj(PackedVector3Array([o.position]), Gra.ODSTEP)
			var pola := [s.najblizsze(o.get_meta("stan_przy", o.position + Vector3(sin(o.rotation.y), 0, cos(o.rotation.y)) * 0.8))]
			for p: Punkt in w.punkty.get_children():
				pola.append(s.najblizsze(p.stan_przy if p.stan_przy != Vector3.INF else p.position))
			var naj := INF
			for a: int in pola:
				for b: int in pola:
					if a == b:
						continue
					var d := s.droga(s.punkt(a), b)
					if d.is_empty():
						zle += 1
						print("BRAK DROGI ", n, " ", o.name, " ", s.punkt(a), " ", s.punkt(b))
					var q := s.punkt(a)
					for k in d:
						for t in 21:
							var m := q.lerp(k, t / 20.0)
							naj = minf(naj, Vector2(m.x - o.position.x, m.z - o.position.z).length())
						q = k
			if naj < 0.5:
				zle += 1
			print("%s %s najbliżej %.2f m" % [n, o.name, naj])
		w.queue_free()
	print("ŹLE %d" % zle if zle else "OK omijanie")
	get_tree().quit()
