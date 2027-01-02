class_name Czolowka
extends CanvasLayer
## Kamera filmu otwierającego i menu główne. Same ujęcia i napisy są w fabula/czolowka.gd.
## Pominięcie kończy wszystkie czekania naraz.

const KADRY := {  ## ujęcie: [obraz, drugi obraz, mapa głębi]
	miasto = ["miasto", "miasto", "miasto_z"], tuby = ["tuby", "tuby", "tuby_z"], budka = ["budka", "budka", "budka_z"],
	klatka = ["klatka", "ciemno", "klatka_z"], kreda = ["kreda", "kreda", "kreda_z"], biuro = ["biuro", "biuro", "biuro_z"],
	twarz = ["t_cien", "t_swiatlo", "twarz_z"]}
const ZYCIE := {  ## co żyje w kadrze: dym (skąd x, y, siła, rozchodzenie się), oddech postaci, bąbelki w tubach, pył w świetle
	miasto = {oddech = 1.3}, tuby = {babelki = 1.0}, budka = {oddech = 1.0}, klatka = {oddech = 1.0, pyl = 1.0}, kreda = {pyl = 1.0},
	biuro = {oddech = 0.8, dym = Vector4(0.516, 0.37, 1.0, 0.16)}, twarz = {oddech = 1.2, dym = Vector4(0.1, 0.98, 0.7, 0.22)}}

var g: Gra
var pominiete := false
var _mat: ShaderMaterial
var _ruch := Callable()       ## (sekundy, postęp 0..1, wygładzony postęp) -> ustawienia kamery
var _dlugosc := 1.0
var _s := 0.0
var _mysz := Vector2.ZERO
var _z_mysza := false
var _glebia := 1.0
var _w_menu := false

var _obraz: ColorRect
var _pasy: Array[ColorRect] = []
var _cien: ColorRect
var _napis: Label
var _czeka_na_glos := false  ## przy włączonym lektorze ujęcie stoi, aż kwestia się skończy
var _logo: Control
var _litery: Array[TextureRect] = []
var _pomin: Button
var _menu: VBoxContainer
var _karta: Control


func start(gra: Gra) -> void:
	g = gra
	_zbuduj()
	await _czolowka()


func _zbuduj() -> void:
	var tlo := _pelny(ColorRect.new())
	tlo.color = Color(0.012, 0.008, 0.012)
	tlo.mouse_filter = Control.MOUSE_FILTER_STOP
	_mat = ShaderMaterial.new()
	_mat.shader = load("res://grafika/shadery/film.gdshader")
	_obraz = _pelny(ColorRect.new())
	_obraz.material = _mat
	_cien = _pelny(ColorRect.new())
	var c := ShaderMaterial.new()
	c.shader = load("res://grafika/shadery/cien_menu.gdshader")
	_cien.material = c
	_cien.modulate.a = 0.0
	for i in 2:
		var p := ColorRect.new()
		p.color = tlo.color
		p.anchor_right = 1.0
		p.anchor_top = 0.0 if i == 0 else 0.91
		p.anchor_bottom = 0.09 if i == 0 else 1.0
		p.mouse_filter = Control.MOUSE_FILTER_IGNORE
		add_child(p)
		_pasy.append(p)
	_logo = Control.new()
	_logo.mouse_filter = Control.MOUSE_FILTER_IGNORE
	add_child(_logo)
	for i in 8:
		var l := g.ui._obraz(load("res://grafika/film/logo_%d.png" % i), TextureRect.STRETCH_KEEP_ASPECT)
		_logo.add_child(l)
		_litery.append(l)
	_logo.visible = false
	_napis = g.ui.napis("", "literata_kursywa", 25, Color("f3ead6"), true)
	_napis.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	_napis.vertical_alignment = VERTICAL_ALIGNMENT_CENTER
	_napis.anchor_right = 1.0
	_napis.offset_left = 60
	_napis.offset_right = -60
	g.ui._cien_tekstu(_napis)
	add_child(_napis)
	_pomin = g.ui.guzik("Pomiń", _koniec, "maszyna", 16, Color("a59c8b"))
	_pomin.set_anchors_preset(Control.PRESET_BOTTOM_RIGHT)
	_pomin.grow_horizontal = Control.GROW_DIRECTION_BEGIN
	_pomin.grow_vertical = Control.GROW_DIRECTION_BEGIN
	_pomin.offset_right = -14
	_pomin.offset_bottom = -12
	_pomin.focus_mode = Control.FOCUS_NONE
	add_child(_pomin)
	_menu = VBoxContainer.new()
	_menu.anchor_top = 1.0
	_menu.anchor_bottom = 1.0
	_menu.offset_left = 76
	_menu.offset_bottom = -46
	_menu.grow_vertical = Control.GROW_DIRECTION_BEGIN
	_menu.custom_minimum_size.x = 400
	_menu.visible = false
	add_child(_menu)


func _pelny(k: Control) -> Control:
	k.set_anchors_preset(Control.PRESET_FULL_RECT)
	k.mouse_filter = Control.MOUSE_FILTER_IGNORE
	add_child(k)
	return k


# ── kamera ujęcia ────────────────────────────────────────────────────────

func _process(dt: float) -> void:
	if g == null:
		return
	if not _czeka_na_glos:
		_s += dt
	var okno := get_viewport().get_visible_rect().size
	var asp := okno.x / okno.y
	if not _ruch.is_valid():
		_mat.set_shader_parameter("k", 0.0)
	else:
		var p := clampf(_s / _dlugosc, 0.0, 1.0)
		var f: Dictionary = _ruch.call(_s, p, p * p * (3.0 - 2.0 * p) * 0.6 + p * 0.4)
		var z: float = f.get("zoom", 1.0)
		var v := Vector2(minf(1.0, asp / 1.7778), minf(1.0, 1.7778 / asp))
		var o := v / z / 2.0
		var m := get_viewport().get_mouse_position() / okno - Vector2(0.5, 0.5)
		_mysz = _mysz.lerp(m, minf(1.0, dt * 2.5))
		_mat.set_shader_parameter("kadr", Vector4(clampf(0.5 + f.get("x", 0.0), o.x, 1.0 - o.x), clampf(0.5 + f.get("y", 0.0), o.y, 1.0 - o.y), v.x, v.y))
		_mat.set_shader_parameter("par", Vector2(f.get("dx", 0.0), f.get("dy", 0.0)) * _glebia + (_mysz * Vector2(0.022, 0.014) if _z_mysza else Vector2.ZERO))
		_mat.set_shader_parameter("czas", fmod(_s, 600.0))
		_mat.set_shader_parameter("zblizenie", z)
		_mat.set_shader_parameter("asp", asp)
		for q in [["mx", 0.0], ["k", 1.0], ["deszcz", 0.0], ["blysk", 0.0]]:
			_mat.set_shader_parameter(q[0], f.get(q[0], q[1]))
	# układ napisu i logo
	var w := minf(okno.x * 0.40, okno.y * 0.70)
	_logo.position = Vector2(okno.x * 0.06 - 20, okno.y * 0.05) if _w_menu else Vector2(okno.x * 0.93 - w, okno.y * 0.24)
	if _w_menu:
		w = minf(okno.x * 0.36, okno.y * 0.60)
	for l in _litery:
		l.size = Vector2(w, w * 624.0 / 1024.0)


func _pokaz(n: String, dlugosc: float, ruch: Callable, mysz := false) -> void:
	for i in 3:
		_mat.set_shader_parameter(["a", "b", "z"][i], load("res://grafika/film/%s.webp" % KADRY[n][i]))
	for c in [["dym", Vector4.ZERO], ["oddech", 0.0], ["babelki", 0.0], ["pyl", 0.0]]:
		_mat.set_shader_parameter(c[0], ZYCIE[n].get(c[0], c[1]))
	_glebia = 0.38  # mocniejszy efekt głębi rozdwajał przedmioty
	_dlugosc = dlugosc
	_ruch = ruch
	_z_mysza = mysz
	_s = 0.0


func _czern() -> void:
	_ruch = Callable()


## Czeka, chyba że gracz pominął czołówkę.
func _cz(sekundy: float) -> void:
	var t := 0.0
	while t < sekundy and not pominiete:
		await get_tree().process_frame
		t += get_process_delta_time()
	_czeka_na_glos = Lektor.mowi()
	while Lektor.mowi() and not pominiete:
		await get_tree().process_frame
	_czeka_na_glos = false


func _powiedz(t: String, styl := "") -> void:
	_napis.modulate.a = 0.0
	await _cz(0.26)
	if pominiete:
		return
	var st: Array = {"": ["literata_kursywa", 25, 0.80, 0.90], "duzy": ["bodoni", 46, 0.0, 1.0], "maszyna": ["maszyna", 22, 0.80, 0.90]}[styl]
	_napis.text = t
	_napis.add_theme_font_override("font", g.ui.czcionki[st[0]])
	_napis.add_theme_font_size_override("font_size", st[1])
	_napis.anchor_top = st[2]
	_napis.anchor_bottom = st[3]
	create_tween().tween_property(_napis, "modulate:a", 1.0, 0.25)
	Lektor.mow(_kto_mowi(t), t)


## Nadpisuje je fabula/czolowka.gd.
func _kto_mowi(_t: String) -> String:
	return "T"

func _ujecia() -> Array[Callable]:
	return []


func _schowaj() -> void:
	create_tween().tween_property(_napis, "modulate:a", 0.0, 0.25)


func _d(nazwa: String) -> void:
	if not pominiete:
		Dzwiek.graj(nazwa)


static func _wej(s: float, a := 0.7) -> float:
	return clampf(s / a, 0.0, 1.0)

static func _bl(s: float) -> float:
	return maxf(0.0, exp(-s * 7.0) + 0.7 * exp(-absf(s - 0.22) * 14.0) - 0.02) if s >= 0.0 else 0.0

static func _lampa(t: float) -> float:
	return 1.0 + 0.035 * sin(t * 9.1) * sin(t * 2.3) - (0.12 if sin(t * 0.7) > 0.985 else 0.0)


# ── film ─────────────────────────────────────────────────────────────────

func _czolowka() -> void:
	pominiete = false
	_w_menu = false
	_menu.visible = false
	_logo.visible = false
	_cien.modulate.a = 0.0
	_pomin.visible = true
	for p in _pasy:
		p.visible = true
	_czern()
	Dzwiek.pokoj("", "ulica")
	Dzwiek.graj("czolowka")
	for u in _ujecia():
		if not pominiete:
			await u.call()
	Dzwiek.ucisz_odglosy()
	_pokaz_menu()


# ── menu ─────────────────────────────────────────────────────────────────

func _koniec() -> void:
	pominiete = true
	Lektor.ucisz()


func _pokaz_menu() -> void:
	_w_menu = true
	pominiete = true
	_napis.modulate.a = 0.0
	_pomin.visible = false
	for p in _pasy:
		p.visible = false
	_logo.visible = true
	for l in _litery:
		l.modulate.a = 1.0
	create_tween().tween_property(_cien, "modulate:a", 1.0, 1.2)
	Dzwiek.pokoj("biuro")
	_pokaz("biuro", 9.0, func(s, _p, _e): return {zoom = 1.05 + 0.05 * sin(s * 0.11), x = -0.02, dx = 0.014 * sin(s * 0.23), dy = 0.006 * sin(s * 0.31), k = _wej(s, 1.2) * _lampa(s)}, true)
	for d in _menu.get_children():
		_menu.remove_child(d)
		d.queue_free()
	var zapis := Stan.pokoj_z_zapisu()
	if zapis != "":
		_pozycja("Kontynuuj", g.fabula.nazwa(zapis), func(_b): _graj(false))
	_pozycja("Nowe śledztwo", "", func(b: Button):
		if zapis != "" and b.text != "Zacząć od nowa? Zapis zniknie":
			b.text = "Zacząć od nowa? Zapis zniknie"
		else:
			_graj(true))
	_pozycja("Zakończenia", "%d z %d" % [Stan.zakonczenia().size(), Zakonczenia.LISTA.size()], func(_b): _zakonczenia())
	_pozycja("Jak grać", "", func(_b): _jak_grac())
	_pozycja("Czytanie dialogów", "włączone" if Lektor.wlaczony else "wyłączone", func(b: Button):
		Lektor.przelacz()
		b.get_child(0).text = "włączone" if Lektor.wlaczony else "wyłączone")
	_pozycja("Obejrzyj czołówkę", "", func(_b): _czolowka())
	_pozycja("Obraz i płynność", "", func(_b): _obraz_i_plynnosc())
	if not OS.has_feature("web"):
		_pozycja("Wyjdź z gry", "", func(_b): get_tree().quit())
	_menu.visible = true
	_menu.get_child(0).grab_focus()


func _pozycja(t: String, dopisek: String, f: Callable) -> void:
	var b := g.ui.guzik(t, func(): pass, "bodoni", 24, Color("d8ccb2"))
	b.alignment = HORIZONTAL_ALIGNMENT_LEFT
	b.custom_minimum_size.y = 44
	b.pressed.connect(func(): f.call(b))
	b.mouse_entered.connect(b.grab_focus)
	var st := StyleBoxTexture.new()
	var gr := Gradient.new()
	gr.set_color(0, Color(1, 0.717, 0.408, 0.24))
	gr.set_color(1, Color(1, 0.717, 0.408, 0.0))
	var gt := GradientTexture2D.new()
	gt.gradient = gr
	st.texture = gt
	b.add_theme_stylebox_override("focus", st)
	if dopisek != "":
		var d := g.ui.napis(dopisek, "maszyna", 15, Color("a59c8b"))
		d.set_anchors_preset(Control.PRESET_CENTER_RIGHT)
		d.grow_horizontal = Control.GROW_DIRECTION_BEGIN
		d.grow_vertical = Control.GROW_DIRECTION_BOTH
		d.offset_right = -12
		b.add_child(d)
	_menu.add_child(b)


func _graj(od_nowa: bool) -> void:
	_menu.visible = false
	await g.ui.zaslona(true)
	var t := create_tween()
	var czarny: ColorRect = _pelny(ColorRect.new())
	czarny.color = Color(0.012, 0.008, 0.012, 0.0)
	t.tween_property(czarny, "color:a", 1.0, 0.5)
	await t.finished
	hide()
	set_process(false)
	g.zacznij(od_nowa)
	queue_free()


func _okno_karty(tytul: String) -> VBoxContainer:
	Dzwiek.graj("papier", 6.0)
	_karta = _pelny(g.ui._z_shaderem("zaluzje", {rozmiar = get_viewport().get_visible_rect().size}))
	_karta.mouse_filter = Control.MOUSE_FILTER_STOP
	var c := CenterContainer.new()
	c.set_anchors_preset(Control.PRESET_FULL_RECT)
	_karta.add_child(c)
	var v := VBoxContainer.new()
	v.add_theme_constant_override("separation", 14)
	c.add_child(v)
	var h := HBoxContainer.new()
	v.add_child(h)
	var n := g.ui.napis(tytul, "bodoni", 28)
	n.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	h.add_child(n)
	var z := g.ui.guzik("Zamknij", _zamknij_karte)
	h.add_child(z)
	z.grab_focus()
	return g.ui._arkusz(v)


func _zamknij_karte() -> void:
	if _karta:
		_karta.queue_free()
		_karta = null
		_menu.get_child(0).grab_focus()


func _zakonczenia() -> void:
	var v := _okno_karty("Zakończenia")
	var moje := Stan.zakonczenia()
	var i := 0
	for k in Zakonczenia.LISTA:
		i += 1
		var mam := moje.has(k)
		v.add_child(g.ui.napis("%d. %s" % [i, Zakonczenia.LISTA[k][0] if mam else "jeszcze nieodkryte"], "maszyna", 17, Color("211b15") if mam else Color("6d604d")))


func _obraz_i_plynnosc() -> void:
	var v := _okno_karty("Obraz i płynność")
	v.add_theme_constant_override("separation", 4)
	var w := get_window().size
	v.add_child(g.ui.napis("Rozdzielczość: %d × %d. Karta graficzna: %s." % [w.x, w.y, RenderingServer.get_video_adapter_name()], "maszyna", 16, Color("6d604d"), true))
	_ustawienie(v, "Jakość", Obraz.opis_poziomu, func():
		if Obraz.automat:
			Obraz.ustaw_poziom(4)
		elif Obraz.poziom > 0:
			Obraz.ustaw_poziom(Obraz.poziom - 1)
		else:
			Obraz.ustaw_poziom(3, true))
	_ustawienie(v, "HDR", Obraz.opis_hdr, Obraz.przelacz_hdr)
	_ustawienie(v, "Pełny ekran", func(): return "włączony" if DisplayServer.window_get_mode() == DisplayServer.WINDOW_MODE_FULLSCREEN else "wyłączony", Obraz.pelny_ekran)
	_ustawienie(v, "Licznik klatek", func(): return "włączony" if Obraz.licznik else "wyłączony", func():
		Obraz.licznik = not Obraz.licznik
		Obraz.zapisz())
	_ustawienie(v, "Test płynności", func(): return "trwa około minuty", func():
		_zamknij_karte()
		g.add_child(load("res://silnik/test_plynnosci.gd").new()))
	v.add_child(g.ui.napis("Automatyczna jakość sama się obniża, kiedy komputer nie nadąża, żeby gra nie zeszła poniżej 30 klatek na sekundę. Test przechodzi przez pięć miejsc i dobiera najlepszą jakość do tego komputera.", "maszyna", 15, Color("6d604d"), true))


func _ustawienie(v: Container, nazwa: String, stan: Callable, f: Callable) -> void:
	var b := g.ui.guzik("%s: %s" % [nazwa, stan.call()], func(): pass, "maszyna_gruba", 17, Color("211b15"))
	for s in ["font_hover_color", "font_focus_color", "font_pressed_color", "font_hover_pressed_color"]:
		b.add_theme_color_override(s, Color("9c211b"))
	b.alignment = HORIZONTAL_ALIGNMENT_LEFT
	b.pressed.connect(func():
		await f.call()
		await get_tree().process_frame
		if is_instance_valid(b):
			b.text = "%s: %s" % [nazwa, stan.call()])
	v.add_child(b)


func _jak_grac() -> void:
	var v := _okno_karty("Jak grać")
	v.add_theme_constant_override("separation", 7)
	for q in [["Chodzenie", "Kliknij miejsce, do którego detektyw ma podejść. Możesz też przytrzymać przycisk, a będzie szedł za kursorem. Działają też strzałki i WASD."],
			["Przedmioty i ludzie", "Kropki pokazują, co można obejrzeć i z kim porozmawiać. Wystarczy w nie kliknąć."],
			["Latarka", "Świeci tam, gdzie patrzy detektyw. Podejdź z nią do ciemnych miejsc, a znajdziesz ukryte ślady. Klawisz F włącza ją i wyłącza."],
			["Tablica", "Wybierz dwa dowody, które do siebie pasują albo sobie przeczą, i naciśnij „Połącz”. Tak powstają wnioski."],
			["Rozmowy", "Dopytuj, a kiedy ktoś kłamie, pokaż mu dowód. Każdy zły dowód skraca papierosa. Kiedy się wypali, rozmowa się kończy."],
			["Kamera", "Przeciągnij, żeby się rozejrzeć. Kółko myszy przybliża obraz. Gra zapisuje się sama."],
			["Głos", "Klawisz G włącza czytanie dialogów, a klawisz C czyta, gdzie jesteś i co masz zrobić."]]:
		v.add_child(g.ui.napis(q[0], "maszyna_gruba", 17, Color("9c211b")))
		v.add_child(g.ui.napis(q[1], "maszyna", 16, Color("211b15"), true))


func _unhandled_key_input(e: InputEvent) -> void:
	if not e.pressed or e.echo:
		return
	if _karta and e.keycode == KEY_ESCAPE:
		_zamknij_karte()
	elif not _w_menu and e.keycode in [KEY_ESCAPE, KEY_SPACE, KEY_ENTER]:
		_koniec()
	else:
		return
	get_viewport().set_input_as_handled()
