extends Node
## Zdjęcia miejsc do obejrzenia po zmianach w grafice: testy/galeria.gd <folder> [miejsca po przecinku] [--hdr2d]
## Uruchamiaj z --fixed-fps 60 i --resolution 2560x1440. „--hdr2d” sprawdza ścieżkę HDR na zwykłym ekranie: obraz powinien wyjść taki sam.

func _ready() -> void:
	var a := OS.get_cmdline_user_args()
	RenderingServer.render_loop_enabled = false  # rysujemy tylko klatki do zapisania, działa dzięki --fixed-fps
	Obraz.pilnuj = false
	Obraz.poziom = 3
	Obraz.zastosuj()
	Stan.bez_zapisu = true
	var g: Gra = load("res://silnik/gra.tscn").instantiate()
	add_child(g)
	for f in ["intro", "ul", "sch", "nadia0", "lab", "latarka", "lena0", "wera1", "kom", "sad", "wil", "cme", "bar0"]:
		Stan.fakty[f] = true
	Stan.dowody.assign(["akta", "foto", "bezpiecznik", "klucze"])
	g.czeka = false
	Stan.szybko = true
	g.swiatlo_wlaczone = true
	g.fabula.nowe_miejsca()  # bez komunikatu o nowych miejscach
	g.ui.zaslona(false)
	for m: String in (Array(a[2].split(",")) if a.size() > 2 and not a[2].begins_with("-") else Fabula.MIEJSCA):
		Stan.pokoj = m
		g.wczytaj_wnetrze(m)
		if g.bohater == null:
			g.bohater = g.stworz_postac("tomasz")
		var w := g.wnetrze.wejscie("")
		g.bohater.ustaw(w.position, w.rotation.y)
		g._od_razu = true
		g.odswiez()
		for i in 60:
			await get_tree().process_frame
		RenderingServer.render_loop_enabled = true
		for i in 2:
			await RenderingServer.frame_post_draw
		RenderingServer.render_loop_enabled = false
		var im := get_viewport().get_texture().get_image()
		if get_window().use_hdr_2d:
			im.convert(Image.FORMAT_RGBAF)
			for y in im.get_height():
				for x in im.get_width():
					im.set_pixel(x, y, im.get_pixel(x, y).linear_to_srgb())
		im.save_png(a[1].path_join(m + ".png"))
		print("ZAPISANE ", m, " ", Time.get_ticks_msec())
	get_tree().quit()
