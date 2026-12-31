extends Node
## Zdjęcia menu, czołówki i okien gry: testy/ekrany.gd <folder> <menu|okna> [--hdr2d] (z --fixed-fps 60)

var _dokad := ""

func zdjecie(n: String) -> void:
	for i in 40:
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
	im.save_png(_dokad.path_join(n + ".png"))
	print("ZAPISANE ", n)


func _ready() -> void:
	var a := OS.get_cmdline_user_args()
	_dokad = a[1]
	RenderingServer.render_loop_enabled = false
	Stan.bez_zapisu = true
	Obraz.pilnuj = false
	var g: Gra = load("res://silnik/gra.tscn").instantiate()
	add_child(g)
	var c: Czolowka = g.get_node("Czolowka")
	if a[2] == "menu":
		await get_tree().create_timer(12.0).timeout
		await zdjecie("czolowka")
		c._koniec()
		for i in 120:
			await get_tree().process_frame
		await zdjecie("menu")
		c._obraz_i_plynnosc()
		await zdjecie("ustawienia")
		get_tree().quit()
		return
	c.hide()
	c.process_mode = Node.PROCESS_MODE_DISABLED
	Stan.szybko = true
	for f in ["intro", "ul", "sch", "nadia0", "lab", "latarka", "weraTu", "wera1", "kania"]:
		Stan.fakty[f] = true
	Stan.dowody.assign(Dowody.LISTA.keys())
	Stan.wnioski.assign(Wnioski.LISTA.slice(0, 9).map(func(w): return w.id))
	Stan.pokoj = "bar"
	g.czeka = false
	g.idz_do("bar", true)
	for i in 60:
		await get_tree().process_frame
	g.zajety = 1
	g.ui.powiedz("B", "Kawa czy coś mocniejszego? O tej porze pytam każdego.", true)
	g.ui._pokaz_wybory([["Kim był Tomek?", "a"], ["Pokaż zdjęcie", "b"], ["Nic, dziękuję", "c"]])
	await zdjecie("rozmowa")
	g.ui.zamknij_rozmowe()
	g.ui.tablica()
	await zdjecie("tablica")
	g.ui.zamknij_ekran()
	g.ui.mapa()
	await zdjecie("mapa")
	g.ui.zamknij_ekran()
	g.ui.pokaz_dowod("notes")
	await zdjecie("dowod")
	get_tree().quit()
