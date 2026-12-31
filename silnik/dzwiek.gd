extends Node
## Muzyka i odgłosy. Pliki leżą w dzwiek/muzyka i dzwiek/odglosy, wystarczy podmienić plik o tej samej nazwie.

const MUZYKA := "res://dzwiek/muzyka/%s.ogg"
const ODGLOSY := "res://dzwiek/odglosy/%s.ogg"

var wyciszony := false
var _muzyka: AudioStreamPlayer
var _tlo: AudioStreamPlayer
var _stare: Array[AudioStreamPlayer] = []
var _glosy: Array[AudioStreamPlayer] = []
var _pliki := {}
var _szyna := -1
var _cicho := 0.0            ## 0 pełna głośność, 1 ściszone pod głosem lektora
var _pod_glosem := false


func _ready() -> void:
	process_mode = Node.PROCESS_MODE_ALWAYS
	_szyna = _nowa_szyna("Tlo")
	for i in 12:
		var g := AudioStreamPlayer.new()
		g.bus = "Tlo"
		add_child(g)
		_glosy.append(g)


func _nowa_szyna(nazwa: String) -> int:
	if AudioServer.get_bus_index(nazwa) < 0:
		AudioServer.add_bus()
		AudioServer.set_bus_name(AudioServer.bus_count - 1, nazwa)
	return AudioServer.get_bus_index(nazwa)


## Lektor ma własną szynę: trochę głośniej, z lekkim pogłosem pokoju i ogranicznikiem.
func szyna_lektora() -> String:
	var i := AudioServer.get_bus_index("Lektor")
	if i < 0:
		i = _nowa_szyna("Lektor")
		AudioServer.set_bus_volume_db(i, 1.6)
		var p := AudioEffectReverb.new()
		p.room_size = 0.25
		p.damping = 0.6
		p.wet = 0.05
		p.dry = 1.0
		AudioServer.add_bus_effect(i, p)
		var o := AudioEffectHardLimiter.new()
		o.ceiling_db = -0.8
		AudioServer.add_bus_effect(i, o)
	return "Lektor"


## Muzyka i deszcz cichną, kiedy ktoś mówi.
func pod_glosem(tak: bool) -> void:
	_pod_glosem = tak


func _process(dt: float) -> void:
	var c := 1.0 if _pod_glosem else 0.0
	if is_equal_approx(_cicho, c):
		return
	_cicho = move_toward(_cicho, c, dt * (8.0 if _pod_glosem else 1.4))
	AudioServer.set_bus_volume_db(_szyna, -8.0 * _cicho)


## Zagraj krótki dźwięk po nazwie pliku.
func graj(nazwa: String, glosnosc := 0.0) -> void:
	var s := _plik(nazwa)
	if s == null:
		return
	var g := _glosy[0]
	for q in _glosy:
		if not q.playing:
			g = q
			break
	_glosy.erase(g)
	_glosy.append(g)
	g.stream = s
	g.volume_db = glosnosc
	g.play()


## Przełącz muzykę i odgłosy tła na dane miejsce. Pusty napis wycisza muzykę (czołówka).
func pokoj(id: String, tlo := "") -> void:
	_muzyka = _podmien(_muzyka, "muzyka_" + id if id != "" else "", 0.0)
	_tlo = _podmien(_tlo, "tlo_" + (tlo if tlo != "" else id), 0.0)


func krok(pokoj_id: String) -> void:
	match pokoj_id:
		"ulica", "cmentarz": graj("krok_mokry_%d" % randi_range(1, 2))
		"lab": graj("krok_lab_%d" % randi_range(1, 2))
		_: graj("krok_%d" % randi_range(1, 3))


func glos(kto: String) -> void:
	if kto != "-":
		graj("glos_%s%d" % [kto, randi_range(1, 2)])


func przelacz() -> bool:
	wyciszony = not wyciszony
	AudioServer.set_bus_mute(_szyna, wyciszony)
	return wyciszony


func ucisz_odglosy() -> void:
	for g in _glosy:
		g.stop()


func _podmien(stary: AudioStreamPlayer, nazwa: String, db: float) -> AudioStreamPlayer:
	var s: AudioStream = _plik(nazwa) if nazwa != "" else null
	if stary and stary.stream == s:
		return stary
	if stary:
		var t := create_tween()
		t.tween_property(stary, "volume_db", -60.0, 1.4)
		t.tween_callback(stary.queue_free)
	if s == null:
		return null
	if s is AudioStreamOggVorbis:
		s.loop = true
	var n := AudioStreamPlayer.new()
	n.stream = s
	n.bus = "Tlo"
	n.volume_db = -40.0
	add_child(n)
	n.play()
	create_tween().tween_property(n, "volume_db", db, 1.4).set_ease(Tween.EASE_OUT).set_trans(Tween.TRANS_EXPO)
	return n


func _plik(nazwa: String) -> AudioStream:
	if not _pliki.has(nazwa):
		var s := (MUZYKA if nazwa.begins_with("muzyka_") or nazwa.begins_with("tlo_") else ODGLOSY) % nazwa
		_pliki[nazwa] = load(s) if ResourceLoader.exists(s) else null
		if _pliki[nazwa] == null:
			push_warning("Brak dźwięku: " + s)
	return _pliki[nazwa]
