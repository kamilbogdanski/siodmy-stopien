extends Node
## Test płynności: przechodzi przez pięć miejsc z latarką i chodzącym detektywem, mierzy każdą klatkę i dobiera
## najlepszą jakość, przy której gra nie schodzi poniżej 30 klatek na sekundę. Wynik zapisuje w user://test_plynnosci.txt.

const MIEJSCA: Array[String] = ["ulica", "cmentarz", "bar", "schody", "lab"]
const NAJMNIEJ := 30.0

var _sekund := 3.0
var _rozgrzewka := 25  ## klatek na shadery, cienie i tekstury
var _napis: Label
var _g: Gra


func _ready() -> void:
	process_mode = Node.PROCESS_MODE_ALWAYS
	_g = get_parent()
	if OS.get_cmdline_user_args().has("--krotko"):  # próba samego testu na komputerze bez karty graficznej
		_sekund = 0.1
		_rozgrzewka = 1
	var w := CanvasLayer.new()
	w.layer = 110
	add_child(w)
	_napis = Label.new()
	_napis.set_anchors_and_offsets_preset(Control.PRESET_CENTER_TOP)
	_napis.grow_horizontal = Control.GROW_DIRECTION_BOTH
	_napis.position.y = 24
	_napis.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	_napis.add_theme_font_size_override("font_size", 20)
	_napis.add_theme_constant_override("outline_size", 8)
	_napis.add_theme_color_override("font_outline_color", Color.BLACK)
	w.add_child(_napis)
	_test()


func _test() -> void:
	Stan.bez_zapisu = true
	Obraz.pilnuj = false
	var glos: bool = Lektor.wlaczony
	Lektor.wlaczony = false
	_g.get_node("Czolowka").hide()
	_g.get_node("Czolowka").process_mode = Node.PROCESS_MODE_DISABLED
	Stan.nowa_gra()
	for f in ["intro", "ul", "sch", "nadia0", "lab", "latarka"]:
		Stan.fakty[f] = true
	Engine.max_fps = 0
	DisplayServer.window_set_vsync_mode(DisplayServer.VSYNC_DISABLED)
	var r := get_window().size
	var linie := PackedStringArray(["Siódmy stopień, test płynności",
		"Karta graficzna: %s (%s)" % [RenderingServer.get_video_adapter_name(), RenderingServer.get_current_rendering_driver_name()],
		"Rozdzielczość: %d × %d, HDR: %s" % [r.x, r.y, Obraz.opis_hdr()], ""])
	var wybrany := 0
	var wynik := []
	for p in range(4, -1, -1):
		Obraz.poziom = p
		Obraz.zastosuj()
		var naj := INF
		var suma := 0.0
		var gdzie := ""
		for m in MIEJSCA:
			_napis.text = "Test płynności: jakość %s, %s" % [Obraz.NAZWY[p], _g.fabula.nazwa(m)]
			var w := await _zmierz(m)
			suma += w[0]
			if w[1] < naj:
				naj = w[1]
				gdzie = _g.fabula.nazwa(m)
		wynik = [suma / MIEJSCA.size(), naj]
		linie.append("Jakość %s: średnio %d kl./s, najwolniej %d kl./s (%s)" % [Obraz.NAZWY[p], roundi(wynik[0]), roundi(naj), gdzie])
		wybrany = p
		if naj >= NAJMNIEJ:
			break
	linie.append("")
	linie.append(("Wybrana jakość: %s. Gra trzyma co najmniej %d kl./s." % [Obraz.NAZWY[wybrany], roundi(NAJMNIEJ)]) if wynik[1] >= NAJMNIEJ
		else "Nawet najniższa jakość schodzi poniżej %d kl./s. Zmniejsz okno gry." % roundi(NAJMNIEJ))
	var t := "\n".join(linie)
	var f := FileAccess.open("user://test_plynnosci.txt", FileAccess.WRITE)
	f.store_string(t)
	f.close()
	print(t)
	DisplayServer.window_set_vsync_mode(DisplayServer.VSYNC_ENABLED)
	Engine.max_fps = ProjectSettings.get_setting("application/run/max_fps", 0)
	Obraz.ustaw_poziom(wybrany, true)
	Obraz.pilnuj = true
	Lektor.wlaczony = glos
	_napis.text = t + "\n\nWynik zapisany. Naciśnij dowolny klawisz albo kliknij."
	_napis.position.y = 60
	if OS.get_cmdline_user_args().has("--test-plynnosci"):
		get_tree().quit()
		return
	set_process_input(true)
	_koniec = true


var _koniec := false


func _input(e: InputEvent) -> void:
	if _koniec and e.is_pressed():
		get_viewport().set_input_as_handled()
		Stan.bez_zapisu = false
		get_tree().reload_current_scene()


## Zwraca [średnia, najwolniejsze]. „Najwolniejsze” to średnia z 5% najdłuższych klatek, żeby nie decydował jeden przypadek.
func _zmierz(m: String) -> Array:
	_g.zajety = 0
	Stan.pokoj = m
	_g.wczytaj_wnetrze(m)
	if _g.bohater == null:
		_g.bohater = _g.stworz_postac("tomasz")
	var we := _g.wnetrze.wejscie("")
	_g.bohater.ustaw(we.position, we.rotation.y)
	_g._od_razu = true
	_g._pola = PackedInt32Array()
	_g.swiatlo_wlaczone = true
	_g.odswiez()
	var s := _g.wnetrze.siatka
	var pola := s.osiagalne(_g.bohater.position)
	for i in _rozgrzewka:
		await get_tree().process_frame
	var czasy := PackedFloat32Array()
	var suma := 0.0
	var nr := 0
	while suma < _sekund * 1000000.0:
		if _g._droga.is_empty():
			nr += 1
			_g.idz(pola[(nr * 7919) % pola.size()])
		var t := Time.get_ticks_usec()
		await get_tree().process_frame
		var d := float(Time.get_ticks_usec() - t)
		czasy.append(d)
		suma += d
	var sr := 1000000.0 * czasy.size() / suma
	czasy.sort()
	var ile := maxi(1, czasy.size() / 20)
	var wolne := 0.0
	for i in ile:
		wolne += czasy[czasy.size() - 1 - i]
	return [sr, 1000000.0 * ile / wolne]
