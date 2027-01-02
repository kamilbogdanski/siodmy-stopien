class_name Interfejs
extends CanvasLayer
## Wszystko, co widać na ekranie poza wnętrzem: kropki, rozmowy, przesłuchania, tablica, akta, mapa i zakończenia.

const KREM := Color("ece2cd")
const PRZYGASZONY := Color("a59c8b")
const LAMPA := Color("ffb768")
const CZERWIEN := Color("d23a30")
const RDZA := Color("9c211b")
const PAPIER := Color("ddd0b2")
const ATRAMENT := Color("211b15")
const NOC := Color(0.024, 0.02, 0.027)

signal dalej(wartosc)

var g: Gra
var rozmowa_otwarta := false
var guziki: Array[Button] = []   ## odpowiedzi widoczne w tej chwili
var czcionki := {}

var _teksty := {}
var _pisze: Tween
var _otwarty: Control            ## ekran na wierzchu
var _kropki: Control
var _naglowek: Control
var _miejsce: Label
var _cel: Label
var _menu: HBoxContainer
var _dlg: Control
var _portret: Portret
var _kto: Label
var _tekst: Label
var _wybory: VBoxContainer
var _papieros: Control
var _cierpliwosc := -1
var _dl_papierosa := 92.0
var _dymek: PanelContainer
var _zaslona: ColorRect
var _tw_dymka: Tween
var _nad: Object                 ## kropka pod kursorem
var _nowe := {}


func _ready() -> void:
	for n in ["bodoni", "literata", "literata_kursywa", "maszyna", "maszyna_gruba"]:
		czcionki[n] = load("res://grafika/czcionki/%s.ttf" % n)
	_teksty = wczytaj_teksty()
	_pelny(_z_shaderem("winieta"))
	_kropki = _pelny(Control.new())
	_kropki.draw.connect(_rysuj_kropki)
	_zbuduj_naglowek()
	_zbuduj_rozmowe()
	_dymek = PanelContainer.new()
	_dymek.add_theme_stylebox_override("panel", _pudlo(PAPIER, 16, 9))
	_dymek.add_child(napis("", "maszyna", 16, ATRAMENT))
	_dymek.modulate.a = 0.0
	_dymek.z_index = 60
	_dymek.mouse_filter = Control.MOUSE_FILTER_IGNORE
	add_child(_dymek)
	_zaslona = ColorRect.new()
	_zaslona.color = Color(0.012, 0.008, 0.012)
	_zaslona.z_index = 50
	_pelny(_zaslona)


# ── małe klocki ──────────────────────────────────────────────────────────

func _pelny(k: Control, rodzic: Node = self) -> Control:
	k.set_anchors_preset(Control.PRESET_FULL_RECT)
	k.mouse_filter = Control.MOUSE_FILTER_IGNORE
	rodzic.add_child(k)
	return k


func _z_shaderem(nazwa: String, d := {}) -> ColorRect:
	var r := ColorRect.new()
	r.material = _shader(nazwa, d)
	return r


func _shader(nazwa: String, d := {}) -> ShaderMaterial:
	var m := ShaderMaterial.new()
	m.shader = load("res://grafika/shadery/%s.gdshader" % nazwa)
	for k in d:
		m.set_shader_parameter(k, d[k])
	return m


func _pudlo(kolor: Color, x := 0.0, y := 0.0) -> StyleBoxFlat:
	var s := StyleBoxFlat.new()
	s.bg_color = kolor
	s.content_margin_left = x
	s.content_margin_right = x
	s.content_margin_top = y
	s.content_margin_bottom = y
	if kolor.a > 0.5:
		s.shadow_color = Color(0, 0, 0, 0.5)
		s.shadow_size = 8
		s.shadow_offset = Vector2(0, 5)
	return s


func napis(t: String, czcionka := "literata", rozmiar := 17, kolor := KREM, zawijaj := false) -> Label:
	var l := Label.new()
	l.text = t
	l.add_theme_font_override("font", czcionki[czcionka])
	l.add_theme_font_size_override("font_size", rozmiar)
	l.add_theme_color_override("font_color", kolor)
	if zawijaj:
		l.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	l.mouse_filter = Control.MOUSE_FILTER_IGNORE
	return l


func guzik(t: String, f: Callable, czcionka := "maszyna", rozmiar := 17, kolor := KREM) -> Button:
	var b := Button.new()
	b.text = t
	b.add_theme_font_override("font", czcionki[czcionka])
	b.add_theme_font_size_override("font_size", rozmiar)
	for s in ["normal", "hover", "pressed", "disabled", "hover_pressed"]:
		b.add_theme_stylebox_override(s, _pudlo(Color.TRANSPARENT, 8, 8))
	var obw := _pudlo(Color.TRANSPARENT, 8, 8)
	obw.draw_center = false
	obw.border_color = Color(LAMPA, 0.6)
	obw.set_border_width_all(1)
	b.add_theme_stylebox_override("focus", obw)
	b.add_theme_color_override("font_color", kolor)
	for s in ["font_hover_color", "font_focus_color", "font_pressed_color", "font_hover_pressed_color"]:
		b.add_theme_color_override(s, LAMPA)
	b.add_theme_color_override("font_disabled_color", Color(PRZYGASZONY, 0.5))
	b.mouse_default_cursor_shape = Control.CURSOR_POINTING_HAND
	b.pressed.connect(func(): Lektor.ucisz(); Dzwiek.graj("klik", 6.0); f.call())
	b.mouse_entered.connect(func(): Lektor.podpowiedz(b.text))
	b.focus_entered.connect(func(): Lektor.podpowiedz(b.text))
	return b


func _obraz(tekstura: Texture2D, tryb := TextureRect.STRETCH_KEEP_ASPECT_COVERED) -> TextureRect:
	var t := TextureRect.new()
	t.texture = tekstura
	t.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
	t.stretch_mode = tryb
	t.mouse_filter = Control.MOUSE_FILTER_IGNORE
	return t


func _cien_tekstu(l: Label) -> void:
	l.add_theme_color_override("font_shadow_color", Color(0, 0, 0, 0.85))
	l.add_theme_constant_override("shadow_offset_x", 0)
	l.add_theme_constant_override("shadow_offset_y", 1)
	l.add_theme_constant_override("shadow_outline_size", 7)


func _wyczysc(k: Node) -> void:
	for d in k.get_children():
		k.remove_child(d)
		d.queue_free()


func zaslona(zakryj: bool) -> void:
	var t := create_tween()
	t.tween_property(_zaslona, "color:a", 1.0 if zakryj else 0.0, 0.01 if Stan.szybko else 0.6)
	await t.finished


func dymek(t: String) -> void:
	_dymek.get_child(0).text = t
	_dymek.reset_size()
	_dymek.position = Vector2((_okno().x - _dymek.size.x) / 2.0, 168)
	if _tw_dymka:
		_tw_dymka.kill()
	_tw_dymka = create_tween()
	_tw_dymka.tween_property(_dymek, "modulate:a", 1.0, 0.25)
	_tw_dymka.tween_interval(2.4)
	_tw_dymka.tween_property(_dymek, "modulate:a", 0.0, 0.4)


func _okno() -> Vector2:
	return get_viewport().get_visible_rect().size


# ── kropki i nagłówek ────────────────────────────────────────────────────

func _process(_dt: float) -> void:
	var widac := g != null and g.zajety == 0 and not g.czeka
	_kropki.visible = widac
	_naglowek.visible = widac
	if widac:
		_nad = kropka_pod(_kropki.get_local_mouse_position())
		Input.set_default_cursor_shape(Input.CURSOR_POINTING_HAND if _nad else Input.CURSOR_ARROW)
		_kropki.queue_redraw()
	if _papieros.visible:
		_dl_papierosa = move_toward(_dl_papierosa, [24.0, 46.0, 69.0, 92.0][clampi(_cierpliwosc, 0, 3)], _dt * 40.0)
		_papieros.queue_redraw()


func kropka_pod(p: Vector2) -> Object:
	var naj: Object = null
	var d0 := 24.0
	for c in g.cele:
		if c.widoczny():
			var d := g.na_ekranie(c).distance_to(p)
			if d < d0:
				d0 = d
				naj = c
	return naj


func _rysuj_kropki() -> void:
	for c in g.cele:
		if not c.widoczny():
			continue
		var p := g.na_ekranie(c)
		var blisko: bool = c == g.najblizszy or c == _nad
		_kropki.draw_circle(p, 9.5, Color(0, 0, 0, 0.35), true, -1, true)
		if c.osoba or c.ukryty or blisko:
			_kropki.draw_circle(p, 9.5, Color(LAMPA, 0.2), true, -1, true)
			_kropki.draw_circle(p, 4.5, LAMPA, true, -1, true)
		elif c.obejrzany and not c.wyjscie:
			_kropki.draw_circle(p, 4.5, Color("b5b0a6"), false, 1.5, true)
		else:
			_kropki.draw_circle(p, 8.5, Color("efe9df", 0.16), true, -1, true)
			_kropki.draw_circle(p, 4.5, Color("efe9df"), true, -1, true)
		if blisko:
			var f: Font = czcionki.literata
			var w := f.get_string_size(c.podpis, HORIZONTAL_ALIGNMENT_LEFT, -1, 17).x
			var x := p.x + 16.0
			if x + w > _okno().x - 12.0:
				x = p.x - 16.0 - w
			_kropki.draw_string_outline(f, Vector2(x, p.y + 6), c.podpis, HORIZONTAL_ALIGNMENT_LEFT, -1, 17, 7, Color(0, 0, 0, 0.8))
			_kropki.draw_string(f, Vector2(x, p.y + 6), c.podpis, HORIZONTAL_ALIGNMENT_LEFT, -1, 17, KREM)


func _zbuduj_naglowek() -> void:
	_naglowek = _pelny(Control.new())
	_miejsce = napis("", "bodoni", 23)
	_miejsce.position = Vector2(20, 18)
	_cel = napis("", "maszyna", 15, Color("d2c7b0"), true)
	_cel.position = Vector2(20, 50)
	_cel.size = Vector2(430, 40)
	for l in [_miejsce, _cel]:
		_cien_tekstu(l)
		_naglowek.add_child(l)
	_menu = HBoxContainer.new()
	_menu.set_anchors_preset(Control.PRESET_TOP_RIGHT)
	_menu.grow_horizontal = Control.GROW_DIRECTION_BEGIN
	_menu.offset_right = -14
	_menu.offset_top = 12
	_menu.add_theme_constant_override("separation", 6)
	_naglowek.add_child(_menu)
	for q in [["Latarka", func(): g.przelacz_latarke()], ["Tablica", tablica], ["Akta", akta], ["Mapa", mapa],
			["Dźwięk", func(): Dzwiek.przelacz(); odswiez_naglowek()], ["Głos", func(): Lektor.przelacz(); odswiez_naglowek()], ["Pełny ekran", pelny_ekran]]:
		var b := guzik(q[0], q[1], "maszyna", 16)
		b.name = q[0]
		b.focus_mode = Control.FOCUS_NONE
		var kr := ColorRect.new()
		kr.name = "Nowe"
		kr.color = CZERWIEN
		kr.size = Vector2(7, 7)
		kr.position = Vector2(-1, 6)
		kr.visible = false
		b.add_child(kr)
		_menu.add_child(b)


func pelny_ekran() -> void:
	Obraz.pelny_ekran()


func odswiez_naglowek() -> void:
	if g.wnetrze == null:
		return
	_miejsce.text = g.fabula.nazwa(Stan.pokoj)
	_cel.text = g.fabula.dziennik.cel()
	_menu.get_node("Latarka").add_theme_color_override("font_color", LAMPA if g.swiatlo_wlaczone else KREM)
	_menu.get_node("Dźwięk").add_theme_color_override("font_color", PRZYGASZONY if Dzwiek.wyciszony else KREM)
	_menu.get_node("Dźwięk").text = "Dźwięk: nie" if Dzwiek.wyciszony else "Dźwięk"
	_menu.get_node("Akta/Nowe").visible = _nowe.has("akta")
	_menu.get_node("Mapa/Nowe").visible = _nowe.has("mapa")


# ── rozmowa ──────────────────────────────────────────────────────────────

func _zbuduj_rozmowe() -> void:
	_dlg = _pelny(Control.new())
	_dlg.mouse_filter = Control.MOUSE_FILTER_STOP
	_dlg.gui_input.connect(func(e):
		if e is InputEventMouseButton and e.pressed and e.button_index == MOUSE_BUTTON_LEFT: _pospiesz())
	_dlg.visible = false
	var tlo := _z_shaderem("rozmowa")
	tlo.mouse_filter = Control.MOUSE_FILTER_IGNORE
	tlo.anchor_top = 0.28
	tlo.anchor_right = 1.0
	tlo.anchor_bottom = 1.0
	_dlg.add_child(tlo)
	_portret = Portret.new()
	_portret.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
	_portret.stretch_mode = TextureRect.STRETCH_KEEP_ASPECT
	_portret.mouse_filter = Control.MOUSE_FILTER_IGNORE
	_portret.material = _shader("portret")
	_portret.anchor_left = 1.0
	_portret.anchor_right = 1.0
	_portret.anchor_top = 0.2
	_portret.anchor_bottom = 1.0
	_portret.offset_left = -540
	_portret.offset_right = -36
	_dlg.add_child(_portret)
	var v := VBoxContainer.new()
	v.name = "Panel"
	v.anchor_top = 1.0
	v.anchor_bottom = 1.0
	v.anchor_right = 0.0
	v.grow_vertical = Control.GROW_DIRECTION_BEGIN
	v.offset_left = 60
	v.offset_right = 740
	v.offset_bottom = -20
	v.custom_minimum_size = Vector2(680, 236)
	v.mouse_filter = Control.MOUSE_FILTER_IGNORE
	v.add_theme_constant_override("separation", 8)
	_dlg.add_child(v)
	var gora := HBoxContainer.new()
	gora.mouse_filter = Control.MOUSE_FILTER_IGNORE
	_kto = napis("", "bodoni", 21, LAMPA)
	_kto.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	gora.add_child(_kto)
	_papieros = Control.new()
	_papieros.custom_minimum_size = Vector2(96, 24)
	_papieros.visible = false
	_papieros.mouse_filter = Control.MOUSE_FILTER_IGNORE
	_papieros.draw.connect(_rysuj_papierosa)
	gora.add_child(_papieros)
	v.add_child(gora)
	_tekst = napis("", "literata", 21, KREM, true)
	_tekst.custom_minimum_size = Vector2(0, 96)
	_tekst.visible_characters_behavior = TextServer.VC_CHARS_AFTER_SHAPING
	_tekst.add_theme_constant_override("line_spacing", 5)
	v.add_child(_tekst)
	_wybory = VBoxContainer.new()
	_wybory.size_flags_vertical = Control.SIZE_EXPAND | Control.SIZE_SHRINK_END
	_wybory.mouse_filter = Control.MOUSE_FILTER_IGNORE
	_wybory.add_theme_constant_override("separation", 0)
	v.add_child(_wybory)


func _rysuj_papierosa() -> void:
	var x := 96.0 - _dl_papierosa
	_papieros.draw_circle(Vector2(x + 1, 12), 7, Color(1, 0.4, 0.1, 0.25), true, -1, true)
	_papieros.draw_rect(Rect2(x + 6, 8, maxf(0, _dl_papierosa - 30), 8), Color("efe8d8"))
	_papieros.draw_rect(Rect2(72, 8, 24, 8), Color("c0813c"))
	_papieros.draw_rect(Rect2(x + 3, 8, 3, 8), Color("8a857b"))
	_papieros.draw_rect(Rect2(x, 8, 3, 8), Color("ff7a2a"))


func _pospiesz() -> void:
	if _pisze and _pisze.is_running():
		_pisze.kill()
		_tekst.visible_ratio = 1.0
		dalej.emit(null)
	elif guziki.size() == 1 and guziki[0].has_meta("dalej"):
		guziki[0].pressed.emit()


func _unhandled_key_input(e: InputEvent) -> void:
	if not e.pressed or e.echo or g == null or g.czeka:
		return
	if e.keycode == KEY_ESCAPE and _otwarty and _otwarty.has_meta("zamknij"):
		_otwarty.get_meta("zamknij").call()
	elif _otwarty == null and rozmowa_otwarta:
		if e.keycode in [KEY_ENTER, KEY_SPACE, KEY_KP_ENTER]:
			_pospiesz()
		elif e.keycode >= KEY_1 and e.keycode <= KEY_9 and e.keycode - KEY_1 < guziki.size():
			guziki[e.keycode - KEY_1].pressed.emit()
		else:
			return
	else:
		return
	get_viewport().set_input_as_handled()


func _pokaz_wybory(lista: Array, wiersz := false) -> void:
	_schowaj_wybory()
	var rodzic: Container = _wybory
	for q in lista:
		if q is Array and q.is_empty():
			continue
		if wiersz and guziki.size() % 2 == 0:
			rodzic = HBoxContainer.new()
			rodzic.add_theme_constant_override("separation", 24)
			_wybory.add_child(rodzic)
		var wartosc: Variant = q[1]
		var b := guzik(q[0], func(): dalej.emit(wartosc), "literata", 18, LAMPA if q.size() > 2 else KREM)
		b.alignment = HORIZONTAL_ALIGNMENT_LEFT
		b.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
		b.size_flags_horizontal = Control.SIZE_EXPAND_FILL
		b.custom_minimum_size.y = 46
		for s in ["normal", "hover", "pressed"]:
			var k := _pudlo(Color.TRANSPARENT, 2, 8)
			k.border_width_top = 1
			k.border_color = Color(LAMPA, 0.5) if s == "hover" else Color(KREM, 0.18)
			b.add_theme_stylebox_override(s, k)
		rodzic.add_child(b)
		guziki.append(b)


func _schowaj_wybory() -> void:
	guziki.clear()
	_wyczysc(_wybory)


## Jedna kwestia. Jeśli „zostaw” jest prawdą, nie ma przycisku „Dalej”, bo zaraz pojawią się odpowiedzi.
func powiedz(kto: String, tekst: String, zostaw := false) -> void:
	var gl: Array = Osoby.GLOSY[kto]
	g.blokuj(true)
	rozmowa_otwarta = true
	_dlg.visible = true
	_schowaj_wybory()
	_kto.text = gl[0]
	_portret.visible = gl[1] != ""
	if gl[1] != "":
		_portret.pokaz(gl[1])
		_portret.mow(kto, tekst)
	else:
		_portret.schowaj()
	_tekst.add_theme_font_override("font", czcionki["literata_kursywa" if kto == "-" else "literata"])
	_tekst.add_theme_color_override("font_color", Color("d9ceb8") if kto == "-" else KREM)
	_tekst.text = tekst
	if Lektor.wlaczony:
		Lektor.mow(kto, tekst)
	else:
		Dzwiek.glos(kto)
	var osoba: Postac = g.osoby.get(gl[1])
	g.skupienie = osoba
	for p: Postac in g.osoby.values():
		p.mowi = p == osoba
	g.bohater.mowi = osoba == null and gl[1] == "tomasz"
	_tekst.visible_ratio = 0.0
	_pisze = create_tween()
	_pisze.tween_property(_tekst, "visible_ratio", 1.0, 0.001 if Stan.szybko else tekst.length() * 0.011)
	var p := _pisze
	_pisze.finished.connect(func():
		if p == _pisze: dalej.emit(null))
	await dalej
	_pisze = null
	if not zostaw:
		_schowaj_wybory()
		var b := guzik("Dalej", func(): dalej.emit(null), "maszyna", 17, LAMPA)
		b.set_meta("dalej", true)
		b.size_flags_horizontal = Control.SIZE_SHRINK_END
		_wybory.add_child(b)
		guziki.append(b)
		await dalej
		_schowaj_wybory()
	g.blokuj(false)


## Siła głosu osoby, która teraz mówi, od 0 do 1.
func sila_glosu() -> float:
	return _portret.sila if rozmowa_otwarta else 0.0


func zamknij_rozmowe() -> void:
	rozmowa_otwarta = false
	_dlg.visible = false
	_papieros.visible = false
	_cierpliwosc = -1
	_schowaj_wybory()
	for p: Postac in g.osoby.values():
		p.mowi = false
	if g.bohater:
		g.bohater.mowi = false


## Cała scena z plików .txt w folderze fabula. Wstawki zamieniają {klucz} w tekście na podaną wartość.
func rozmowa(klucz: String, wstawki := {}) -> void:
	assert(_teksty.has(klucz), "Brak rozmowy: " + klucz)
	for l in _warunki(_teksty.get(klucz, "")).format(wstawki).split("\n", false):
		var i := l.find(":")
		if i > 0:
			await powiedz(l.left(i).strip_edges(), l.substr(i + 1).strip_edges())


## Pokazuje odpowiedzi [[tekst, wartość], ...] i zwraca wartość wybranej.
func wybierz(lista: Array, kto := "-", pytanie := "") -> Variant:
	if pytanie != "":
		await powiedz(kto, pytanie, true)
	g.blokuj(true)
	rozmowa_otwarta = true
	_dlg.visible = true
	_pokaz_wybory(lista)
	for b in guziki:
		Lektor.dopowiedz("I", b.text)
	var w: Variant = await dalej
	_schowaj_wybory()
	g.blokuj(false)
	return w


## Przesłuchanie. Każde zeznanie: {t = tekst, p = klucz rozmowy po „Dopytaj”, e = {dowód: funkcja}, jesli = warunek}.
## Zwraca „ok”, gdy ktoś pękł, „out”, gdy skończyła się cierpliwość, i „x”, gdy gracz przerwał.
func przesluchanie(kto: String, zeznania: Array, zlamany: Callable) -> String:
	var i := 0
	var wynik := ""
	g.blokuj(true)
	_cierpliwosc = 3
	_dl_papierosa = 92.0
	while wynik == "":
		_papieros.visible = true
		var lista := zeznania.filter(func(q): return not q.has("jesli") or q.jesli.call())
		i = posmod(i, lista.size())
		var z: Dictionary = lista[i]
		await powiedz(kto, z.t, true)
		_pokaz_wybory([["Dopytaj", "p"], ["Pokaż dowód", "e", 1], ["Skończ rozmowę", "x"], ["Dalej (%d/%d)" % [i + 1, lista.size()], "n"]], true)
		var a: String = await dalej
		_schowaj_wybory()
		match a:
			"n": i += 1
			"x": wynik = "x"
			"p": await rozmowa(z.p)
			"e":
				var e := await wybierz_dowod("Który dowód pokazać?")
				if e == "":
					continue
				if z.get("e", {}).has(e):
					Dzwiek.graj("trafienie")
					await z.e[e].call()
					if zlamany.call():
						wynik = "ok"
				else:
					_cierpliwosc -= 1
					Dzwiek.graj("pudlo", 4.0)
					await powiedz(kto, "A co to ma wspólnego?")
					await powiedz("-", "Zły trop. Jeszcze kilka takich pytań i skończymy rozmowę.")
					if _cierpliwosc <= 0:
						wynik = "out"
	_papieros.visible = false
	g.blokuj(false)
	return wynik


## Teksty wszystkich rozmów. Klucz to nazwa pliku i fragmentu: „bruno.pierwszy” to [pierwszy] z bruno.txt.
static func wczytaj_teksty() -> Dictionary:
	var d := {}
	for folder in ["res://fabula", "res://fabula/miejsca", "res://fabula/rozmowy"]:
		for plik in DirAccess.get_files_at(folder):
			if plik.get_extension() != "txt":
				continue
			var klucz := ""
			for l in FileAccess.get_file_as_string(folder + "/" + plik).split("\n"):
				if l.begins_with("#"):
					continue
				if l.begins_with("[") and l.strip_edges().ends_with("]"):
					klucz = plik.get_basename() + "." + l.strip_edges().trim_prefix("[").trim_suffix("]")
					d[klucz] = ""
				elif klucz != "":
					d[klucz] += l + "\n"
	return d


## Rozwija zapis {wiem:ja|tekst A|tekst B}.
func _warunki(t: String) -> String:
	var r := RegEx.create_from_string("(?s)\\{((?:wiem|mam|brak|fakt):[^|}]+)\\|([^|]*)\\|([^}]*)\\}")
	var m := r.search(t)
	while m:
		var ok := true
		for w in m.get_string(1).split(","):
			var q := w.split(":")
			match q[0]:
				"wiem": ok = ok and Stan.wiem(q[1])
				"mam": ok = ok and Stan.mam(q[1])
				"brak": ok = ok and not Stan.mam(q[1])
				"fakt": ok = ok and Stan.fakt(q[1])
		t = t.left(m.get_start()) + m.get_string(2 if ok else 3) + t.substr(m.get_end())
		m = r.search(t)
	return t


# ── ekrany ───────────────────────────────────────────────────────────────

## Pusty ekran z tytułem, przyciskami i przewijaną treścią. Zwraca pojemnik na treść.
func _ekran(tytul: Variant, przyciski: Array, zamknij: Callable, napis_zamknij := "Zamknij") -> VBoxContainer:
	g.blokuj(true)
	Dzwiek.graj("papier", 6.0)
	var e := _pelny(_z_shaderem("zaluzje", {rozmiar = _okno()}))
	e.mouse_filter = Control.MOUSE_FILTER_STOP
	e.z_index = 30
	var mg := MarginContainer.new()
	_pelny(mg, e)
	for m in ["left", "right"]:
		mg.add_theme_constant_override("margin_" + m, 28)
	mg.add_theme_constant_override("margin_top", 16)
	var v := VBoxContainer.new()
	v.add_theme_constant_override("separation", 10)
	mg.add_child(v)
	var h := HBoxContainer.new()
	h.add_theme_constant_override("separation", 20)
	v.add_child(h)
	if tytul is Control:
		h.add_child(tytul)
	else:
		h.add_child(napis(tytul, "bodoni", 28))
	var wolne := Control.new()
	wolne.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	h.add_child(wolne)
	for p in przyciski:
		h.add_child(p)
	var z := func():
		if is_instance_valid(e) and not e.is_queued_for_deletion():
			e.queue_free()
			_otwarty = null
			g.blokuj(false)
			zamknij.call()
	e.set_meta("zamknij", z)
	h.add_child(guzik(napis_zamknij, z))
	var s := ScrollContainer.new()
	s.name = "Przewijanie"
	s.size_flags_vertical = Control.SIZE_EXPAND_FILL
	s.horizontal_scroll_mode = ScrollContainer.SCROLL_MODE_DISABLED
	v.add_child(s)
	var srodek := CenterContainer.new()
	srodek.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	s.add_child(srodek)
	var t := VBoxContainer.new()
	t.custom_minimum_size.x = 1000
	t.add_theme_constant_override("separation", 16)
	srodek.add_child(t)
	_otwarty = e
	return t


func zamknij_ekran() -> void:
	if _otwarty and _otwarty.has_meta("zamknij"):
		_otwarty.get_meta("zamknij").call()


func _karta(klucz: String, f: Callable) -> Button:
	var b := Button.new()
	b.size = Vector2(150, 206)
	b.pivot_offset = b.size / 2
	b.name = klucz
	for s in ["normal", "hover", "pressed", "focus"]:
		var st := _pudlo(Color("e2d9c4"))
		if s == "focus":
			st.draw_center = false
			st.shadow_size = 0
		b.add_theme_stylebox_override(s, st)
	b.mouse_default_cursor_shape = Control.CURSOR_POINTING_HAND
	var o := _obraz(load("res://grafika/dowody/%s.webp" % klucz))
	o.material = _shader("stare_zdjecie")
	o.position = Vector2(8, 8)
	o.size = Vector2(134, 134)
	b.add_child(o)
	var l := napis(Dowody.LISTA[klucz][0], "maszyna", 14, ATRAMENT, true)
	l.position = Vector2(9, 148)
	l.size = Vector2(132, 50)
	l.add_theme_constant_override("line_spacing", 0)
	b.add_child(l)
	b.pressed.connect(func(): Dzwiek.graj("klik", 6.0); f.call(klucz))
	return b


## Dowody rozłożone na blacie, każdy trochę krzywo.
func _rozloz(rodzic: Control, klucze: Array, f: Callable, puste := false) -> Dictionary:
	var pole := Control.new()
	rodzic.add_child(pole)
	var d := {}
	for i in klucze.size():
		var k: String = klucze[i]
		var p := Vector2((i % 6) * 169 + 2, int(i / 6.0) * 226 + 10)
		if puste and not Stan.mam(k):
			var q := napis("?", "bodoni", 34, Color("8c7a62"))
			q.position = p
			q.size = Vector2(150, 206)
			q.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
			q.vertical_alignment = VERTICAL_ALIGNMENT_CENTER
			q.add_theme_stylebox_override("normal", _pudlo(Color(0, 0, 0, 0.3)))
			pole.add_child(q)
			continue
		var c := _karta(k, f)
		c.position = p
		c.rotation = deg_to_rad([-1.4, 1.1, 0.0, -0.6, 0.8][i % 5])
		pole.add_child(c)
		d[k] = c
	pole.custom_minimum_size = Vector2(1000, ceilf(klucze.size() / 6.0) * 226 + 14)
	return d


## Duże zbliżenie dowodu z opisem.
## Obraz rzeczy, która nie jest dowodem: zdjęcie na ścianie, widok z okna. Opowiada o niej rozmowa zaraz po nim.
func pokaz_widok(klucz: String, tytul: String) -> void:
	await pokaz_dowod(klucz, "", tytul)


func pokaz_dowod(klucz: String, opis := "", tytul := "") -> void:
	g.blokuj(true)
	var tekst: Array = [tytul, ""] if tytul != "" else Dowody.LISTA.get(klucz, ["Obrys kredą", ""])
	var poprz := _otwarty
	var e := _pelny(_z_shaderem("zaluzje", {jasny = Color("1d1410"), ciemny = Color("050405"), ognisko = Vector2(0.5, 0.4), paski = 0.015, rozmiar = _okno()}))
	e.mouse_filter = Control.MOUSE_FILTER_STOP
	e.z_index = 35
	var c := CenterContainer.new()
	_pelny(c, e)
	var v := VBoxContainer.new()
	v.add_theme_constant_override("separation", 12)
	c.add_child(v)
	var b := minf(_okno().y * 0.58, 560)
	var ramka := PanelContainer.new()
	ramka.add_theme_stylebox_override("panel", _pudlo(Color("e2d9c4"), 9, 9))
	ramka.size_flags_horizontal = Control.SIZE_SHRINK_CENTER
	var okno := Control.new()
	okno.custom_minimum_size = Vector2(b, b)
	okno.clip_contents = true
	var o := _obraz(load("res://grafika/dowody/%s.webp" % klucz))
	o.size = Vector2(b, b)
	o.pivot_offset = o.size / 2
	o.scale = Vector2.ONE * 1.09
	okno.add_child(o)
	ramka.add_child(okno)
	v.add_child(ramka)
	var t := napis(tekst[0], "bodoni", 25)
	t.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	v.add_child(t)
	var p := napis(opis if opis != "" else tekst[1], "literata", 18, Color("d3c8b3"), true)
	p.custom_minimum_size.x = 560
	p.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	v.add_child(p)
	var d := guzik("Dalej", func(): dalej.emit(null), "maszyna", 17, LAMPA)
	d.set_meta("dalej", true)
	d.size_flags_horizontal = Control.SIZE_SHRINK_CENTER
	v.add_child(d)
	d.grab_focus()
	if opis == "" and tytul == "":
		Lektor.mow("I", tekst[0])
		if tekst[1] != "":
			Lektor.dopowiedz("I", tekst[1])
	guziki = [d]
	_otwarty = e
	e.set_meta("zamknij", func(): dalej.emit(null))
	create_tween().tween_property(o, "scale", Vector2.ONE, 9.0).set_ease(Tween.EASE_OUT).set_trans(Tween.TRANS_QUAD)
	await dalej
	guziki.clear()
	_otwarty = poprz if is_instance_valid(poprz) else null
	e.queue_free()
	g.blokuj(false)


func nowy_dowod(klucz: String) -> void:
	_nowe["akta"] = true
	dymek("Nowy dowód: " + Dowody.LISTA[klucz][0])
	odswiez_naglowek()


signal _wybrano(klucz)

## Gracz wskazuje jeden ze znalezionych dowodów. Pusty napis, jeśli się rozmyślił.
func wybierz_dowod(tytul: String) -> String:
	var wybor := [""]
	var t := _ekran(tytul, [], func(): _wybrano.emit.call_deferred(wybor[0]), "Wróć")
	_rozloz(t, Stan.dowody, func(k):
		wybor[0] = k
		zamknij_ekran())
	return await _wybrano


# ── tablica śledcza ──────────────────────────────────────────────────────

var _zaznaczone: Array[String] = []

func tablica() -> void:
	_zaznaczone.clear()
	var t := _ekran("Tablica śledcza", [guzik("Połącz", _polacz, "maszyna", 17, LAMPA)], func(): g.fabula.dokoncz_wniosek())
	var e := _otwarty
	e.material.set_shader_parameter("jasny", Color("5b3b23"))
	e.material.set_shader_parameter("ciemny", Color("1c110b"))
	e.material.set_shader_parameter("ognisko", Vector2(0.5, 0.25))
	e.material.set_shader_parameter("promien", 0.8)
	e.set_meta("tresc", t)
	_rysuj_tablice()


func _rysuj_tablice() -> void:
	var t: VBoxContainer = _otwarty.get_meta("tresc")
	_wyczysc(t)
	var karty := _rozloz(t, Dowody.LISTA.keys(), _zaznacz, true)
	_otwarty.set_meta("karty", karty)
	var nici := Control.new()
	nici.mouse_filter = Control.MOUSE_FILTER_IGNORE
	nici.draw.connect(func():
		for w in Wnioski.LISTA:
			if Stan.wiem(w.id):
				var a: Vector2 = karty[w.z[0]].position + Vector2(75, 2)
				var b: Vector2 = karty[w.z[1]].position + Vector2(75, 2)
				var pk := PackedVector2Array()
				for i in 17:
					var s := i / 16.0
					pk.append(a.lerp(b, s) + Vector2(0, sin(s * PI) * 13))
				nici.draw_polyline(pk, Color("b3221c"), 2.5, true)
		for k in karty:
			var p: Vector2 = karty[k].position + Vector2(75, 2)
			nici.draw_circle(p + Vector2(0, 2), 6, Color(0, 0, 0, 0.5), true, -1, true)
			nici.draw_circle(p, 5.5, Color("b3221c"), true, -1, true)
			nici.draw_circle(p - Vector2(1.5, 2), 1.8, Color("ff8a7a"), true, -1, true))
	t.get_child(0).add_child(nici)
	var bylo := false
	for w in Wnioski.LISTA:
		if Stan.wiem(w.id):
			t.add_child(_kartka(w.nazwa, w.tekst))
			bylo = true
	if not bylo:
		t.add_child(_kartka("Brak wniosków", "Wybierz dwa dowody, które do siebie pasują albo sobie przeczą, i naciśnij „Połącz”."))


func _kartka(tytul: String, tekst: String) -> Control:
	var p := PanelContainer.new()
	p.add_theme_stylebox_override("panel", _pudlo(PAPIER, 16, 12))
	var v := VBoxContainer.new()
	v.add_theme_constant_override("separation", 2)
	p.add_child(v)
	if tytul != "":
		v.add_child(napis(tytul, "maszyna_gruba", 16, RDZA, true))
	v.add_child(napis(tekst, "maszyna", 16, ATRAMENT, true))
	return p


func _zaznacz(k: String) -> void:
	if _zaznaczone.has(k):
		_zaznaczone.erase(k)
	else:
		_zaznaczone.append(k)
		if _zaznaczone.size() > 2:
			_zaznaczone.pop_front()
	var karty: Dictionary = _otwarty.get_meta("karty")
	for q in karty:
		for s in ["normal", "hover", "pressed"]:
			var st: StyleBoxFlat = karty[q].get_theme_stylebox(s)
			st.set_border_width_all(0)
			st.set_expand_margin_all(3 if _zaznaczone.has(q) else 0)
			st.set_border_width_all(3 if _zaznaczone.has(q) else 0)
			st.border_color = LAMPA


func _polacz() -> void:
	if _zaznaczone.size() < 2:
		dymek("Najpierw wybierz dwa dowody")
		Lektor.mow("I", "Najpierw wybierz dwa dowody")
		return
	for w in Wnioski.LISTA:
		if not (_zaznaczone.has(w.z[0]) and _zaznaczone.has(w.z[1])):
			continue
		if Stan.wiem(w.id):
			Dzwiek.graj("pudlo", 4.0)
			dymek("To już ustaliłem")
			Lektor.mow("I", "To już ustaliłem")
			return
		Stan.wnioski.append(w.id)
		Stan.do_odegrania = w.id
		Dzwiek.graj("wniosek")
		_zaznaczone.clear()
		_rysuj_tablice()
		dymek("Nowy wniosek: " + w.nazwa)
		Lektor.mow("I", "Nowy wniosek: " + w.nazwa)
		Lektor.dopowiedz("I", w.tekst)
		Stan.zapisz()
		var s: ScrollContainer = _otwarty.find_child("Przewijanie", true, false)
		var e := _otwarty
		await get_tree().process_frame
		if is_instance_valid(s):
			create_tween().tween_property(s, "scroll_vertical", 9000, 0.6)
		if w.auto:
			await Stan.czekaj(1.5)
			if _otwarty == e:
				zamknij_ekran()
		return
	Dzwiek.graj("pudlo", 4.0)
	dymek("Nie widzę tu związku")
	Lektor.mow("I", "Nie widzę tu związku")
	_zaznaczone.clear()
	_rysuj_tablice()


# ── akta i mapa ──────────────────────────────────────────────────────────

func akta() -> void:
	_nowe.erase("akta")
	var h := HBoxContainer.new()
	h.add_theme_constant_override("separation", 10)
	var t := _ekran(h, [], func(): odswiez_naglowek())
	for z in ["Dowody", "Osoby", "Sprawa"]:
		h.add_child(guzik(z, func(): _zakladka(h, t, z), "bodoni", 22, Color("8c8273")))
	_zakladka(h, t, "Dowody")


func _zakladka(h: HBoxContainer, t: VBoxContainer, z: String) -> void:
	for b: Button in h.get_children():
		b.add_theme_color_override("font_color", KREM if b.text == z else Color("8c8273"))
	_wyczysc(t)
	match z:
		"Dowody":
			if Stan.dowody.is_empty():
				t.add_child(_kartka("", "Nic tu jeszcze nie ma. Rozejrzyj się po biurze."))
			else:
				_rozloz(t, Stan.dowody, func(k): pokaz_dowod(k))
		"Osoby":
			var v := _arkusz(t)
			for o in Osoby.w_aktach():
				var r := HBoxContainer.new()
				r.add_theme_constant_override("separation", 16)
				var ra := PanelContainer.new()
				ra.add_theme_stylebox_override("panel", _pudlo(Color("efe7d5"), 5, 5))
				var ob := _obraz(load("res://postacie/%s/portret.webp" % o.id))
				ob.custom_minimum_size = Vector2(80, 100)
				ob.material = _shader("stare_zdjecie", {szarosc = 1.0, kontrast = 1.15})
				ra.add_child(ob)
				ra.size_flags_vertical = Control.SIZE_SHRINK_CENTER
				r.add_child(ra)
				var w := VBoxContainer.new()
				w.size_flags_horizontal = Control.SIZE_EXPAND_FILL
				w.alignment = BoxContainer.ALIGNMENT_CENTER
				w.add_child(napis(o.nazwa, "maszyna_gruba", 17, ATRAMENT))
				w.add_child(napis(o.opis, "maszyna", 17, ATRAMENT, true))
				r.add_child(w)
				v.add_child(r)
		"Sprawa":
			var v := _arkusz(t)
			v.add_child(napis("Teraz: " + g.fabula.dziennik.cel(), "maszyna_gruba", 17, RDZA, true))
			for l in g.fabula.dziennik.wpisy():
				v.add_child(napis(l, "maszyna", 17, ATRAMENT, true))
			v.add_child(napis("Dowody: %d z %d. Wnioski: %d z %d. Odkryte zakończenia: %d z %d." % [Stan.dowody.size(), Dowody.LISTA.size(),
					Stan.wnioski.size(), Wnioski.LISTA.size(), Stan.zakonczenia().size(), Zakonczenia.LISTA.size()], "maszyna", 16, Color("6d604d"), true))


func _arkusz(t: Control) -> VBoxContainer:
	var p := PanelContainer.new()
	p.add_theme_stylebox_override("panel", _pudlo(PAPIER, 28, 28))
	p.custom_minimum_size.x = 720
	p.size_flags_horizontal = Control.SIZE_SHRINK_CENTER
	t.add_child(p)
	var v := VBoxContainer.new()
	v.add_theme_constant_override("separation", 15)
	p.add_child(v)
	return v


## Miejsca, o których cel w dzienniku nie mówi, zapowiada komunikat i znaczek przy mapie.
func nowe_miejsca(lista: Array) -> void:
	if lista.is_empty():
		return
	_nowe["mapa"] = true
	odswiez_naglowek()
	var nazwy := lista.map(func(m): return g.fabula.nazwa(m))
	await Stan.czekaj(2.8)
	dymek(("Nowe miejsca na mapie: " if nazwy.size() > 1 else "Nowe miejsce na mapie: ") + "; ".join(nazwy))
	if g.zajety == 0:
		for n in nazwy:
			Lektor.dopowiedz("I", "Nowe miejsce na mapie: " + n)


## Samochodem jedzie się tylko tam, dokąd nie dojdzie się pieszo z Nadbrzeżnej.
const DOJAZD := ["biuro", "lab", "komisariat", "sadowa", "willa", "cmentarz"]

func samochod() -> void:
	_lista_miejsc("Dokąd jedziemy?", DOJAZD.filter(func(m): return g.fabula.miejsca[m].otwarte()))


func mapa() -> void:
	_nowe.erase("mapa")
	_lista_miejsc("Dokąd teraz?", Fabula.MIEJSCA)


func _lista_miejsc(tytul: String, lista: Array) -> void:
	var t := _ekran(tytul, [], func(): pass)
	var s := GridContainer.new()
	s.columns = 4
	s.add_theme_constant_override("h_separation", 17)
	s.add_theme_constant_override("v_separation", 14)
	t.add_child(s)
	for id in lista:
		var wolno: bool = g.fabula.miejsca[id].otwarte()
		var b := Button.new()
		b.name = id
		b.custom_minimum_size = Vector2(237, 204)
		b.disabled = not wolno
		b.modulate.a = 1.0 if wolno else 0.4
		for q in ["normal", "hover", "pressed", "focus", "disabled"]:
			b.add_theme_stylebox_override(q, StyleBoxEmpty.new())
		var o := _obraz(load("res://scenografia/%s/mapa.webp" % id))
		o.size = Vector2(237, 134)
		o.material = _shader("stare_zdjecie", {szarosc = 0.85 if wolno else 1.0, kontrast = 1.2, jasnosc = 1.15 if wolno else 0.25})
		b.add_child(o)
		if wolno:
			b.mouse_default_cursor_shape = Control.CURSOR_POINTING_HAND
			b.mouse_entered.connect(func(): o.material.set_shader_parameter("szarosc", 0.0))
			b.mouse_exited.connect(func(): o.material.set_shader_parameter("szarosc", 0.85))
		var n := napis(g.fabula.nazwa(id) if wolno else "Miejsce jeszcze nieznane", "bodoni", 17, KREM, true)
		n.size = Vector2(237, 24)
		n.add_theme_constant_override("line_spacing", -2)
		n.position = Vector2(0, 138)
		b.add_child(n)
		var pod: String = "Tu jesteś" if id == Stan.pokoj else g.fabula.miejsca[id].wskazowka() if wolno else ""
		var m := napis(pod, "maszyna", 14, LAMPA)
		m.position = Vector2(0, 162 if n.get_line_count() < 2 else 184)
		b.add_child(m)
		b.pressed.connect(func():
			zamknij_ekran()
			if id != Stan.pokoj:
				g.idz_do(id))
		s.add_child(b)


# ── zakończenie ──────────────────────────────────────────────────────────

func zakonczenie(klucz: String) -> void:
	g.blokuj(true)
	var z: Array = Zakonczenia.LISTA[klucz].duplicate(true)
	var o_werze: String = Zakonczenia.dopisek_o_werze(klucz)
	if o_werze != "":
		z[1].insert(z[1].size() - 1, o_werze)
	Stan.dodaj_zakonczenie(klucz)
	Stan.skasuj_zapis()
	await zaslona(true)
	zamknij_rozmowe()
	Dzwiek.pokoj("schody")
	var e := _pelny(_z_shaderem("zaluzje", {jasny = NOC, ciemny = NOC, paski = 0.03, rozmiar = _okno()}))
	e.mouse_filter = Control.MOUSE_FILTER_STOP
	e.z_index = 45
	var c := CenterContainer.new()
	_pelny(c, e)
	var v := VBoxContainer.new()
	v.add_theme_constant_override("separation", 20)
	c.add_child(v)
	var t := napis(z[0], "bodoni", 72)
	t.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	v.add_child(t)
	var p := napis("", "literata", 20, KREM, true)
	p.custom_minimum_size = Vector2(620, 140)
	p.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	v.add_child(p)
	var st := napis("", "maszyna", 15, PRZYGASZONY)
	st.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	v.add_child(st)
	var b := guzik("Dalej", func(): dalej.emit(null), "maszyna", 17, LAMPA)
	b.set_meta("dalej", true)
	b.size_flags_horizontal = Control.SIZE_SHRINK_CENTER
	v.add_child(b)
	_otwarty = e
	zaslona(false)
	for i in z[1].size():
		p.text = z[1][i]
		if i == 0:
			Lektor.mow("I", z[0])
			Lektor.dopowiedz("-", z[1][i])
		else:
			Lektor.mow("-", z[1][i])
		if i == z[1].size() - 1:
			break
		b.modulate.a = 0.0
		guziki.clear()
		await Stan.czekaj(0.9)
		b.modulate.a = 1.0
		guziki = [b]
		b.grab_focus()
		await dalej
	st.text = "Zakończenie %d z %d. Odkryte: %d. Dowody: %d z %d, wnioski: %d z %d." % [Zakonczenia.LISTA.keys().find(klucz) + 1, Zakonczenia.LISTA.size(),
			Stan.zakonczenia().size(), Stan.dowody.size(), Dowody.LISTA.size(), Stan.wnioski.size(), Wnioski.LISTA.size()]
	b.text = "Wróć do menu"
	guziki = [b]
	g.set_meta("koniec", klucz)
	await dalej
	get_tree().reload_current_scene()
