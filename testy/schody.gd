extends Node
## Sprawdza stopy detektywa na schodach: idzie po obu biegach w górę i w dół i mierzy, o ile but wchodzi w stopień
## i o ile stojąca stopa się ślizga. testy/schody.gd (uruchamiaj z --fixed-fps 60)

func _ready() -> void:
	Stan.bez_zapisu = true
	var g: Gra = load("res://silnik/gra.tscn").instantiate()
	add_child(g)
	Stan.fakty["sch"] = true
	g.czeka = false
	Stan.pokoj = "schody"
	g.wczytaj_wnetrze("schody")
	g.bohater = g.stworz_postac("tomasz")
	g.odswiez()
	var s: Stopy = g.bohater.stopy
	var sz := s.get_skeleton()
	var W := g.wnetrze
	for t in [["bieg 1 w górę", Vector3(-2.3, 0, -0.2), Vector3(-2.3, 1.7, -2.6)], ["bieg 2 w górę", Vector3(-2.3, 1.7, -2.9), Vector3(1.6, 3.4, -2.9)],
			["bieg 2 w dół", Vector3(1.6, 3.4, -2.9), Vector3(-2.3, 1.7, -2.9)], ["bieg 1 w dół", Vector3(-2.3, 1.7, -2.6), Vector3(-2.3, 0, -0.2)]]:
		g.bohater.ustaw(W.siatka.punkt(W.siatka.najblizsze(t[1])), 0.0)
		g.idz(W.siatka.najblizsze(t[2]))
		var wbity := 0.0
		var slizg := 0.0
		var chybione := 0.0
		var klatek := 0
		var byla := [null, null]
		while not g._droga.is_empty() and klatek < 1200:
			await sz.skeleton_updated  # tylko teraz szkielet ma pozę po poprawkach
			klatek += 1
			for k in 2:
				var a: Vector3 = sz.global_transform * sz.get_bone_global_pose(s._kosci[k][2]).origin
				if s._buty.is_empty() or s.miejsce.is_empty() or s.miejsce.k < 0.95:
					byla[k] = null
					continue
				var dno: float = a.y - s._buty[k].wys
				wbity = maxf(wbity, W.schody.pod(a, W.siatka, 0.0) - dno)
				chybione = maxf(chybione, a.distance_to(s._gdzie[k]))
				if byla[k] != null and s.kr > 0.95 and absf(s.miejsce.u - (2 * floori((s.miejsce.u - s._par - k + 1) / 2.0) + s._par + k)) < 0.5:
					slizg = maxf(slizg, Vector2(a.x - byla[k].x, a.z - byla[k].z).length())
				byla[k] = a
		print("%s: %d klatek, but w stopniu najwyżej %.1f cm, ślizg na klatkę %.2f cm, stopa od celu %.1f cm, koniec %s" % [t[0], klatek, wbity * 100, slizg * 100, chybione * 100, g.bohater.position])
	get_tree().quit()
