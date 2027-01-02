class_name Portret
extends TextureRect
## Ruchoma twarz w rozmowie. Usta idą za nagraniem (dzwiek/glosy/usta.txt), a bez głosu za literami tekstu.
## Do tego mruganie, spojrzenia, oddech i drobny ruch głowy. Ułożenia ust i powiek: postacie/<id>/mimika.webp.
## Ten sam zestaw reguł ma wersja przeglądarkowa: przegladarka/silnik/portret.js.

const LITERY := {"a": 3, "ą": 2, "e": 4, "ę": 4, "i": 4, "y": 1, "o": 5, "ó": 5, "u": 5, "m": 0, "b": 0, "p": 0,
	"f": 6, "w": 6, "s": 6, "z": 6, "ś": 6, "ż": 6, "ź": 6, "c": 6, "ć": 6}
const SILA := [0.0, 0.35, 0.7, 1.0, 0.7, 0.55, 0.3]

static var _usta := {}
static var _dane := {}

var sila := 0.0          ## jak szeroko otwarte są usta, od 0 do 1
var _id := ""
var _slad := ""
var _nagranie := false
var _mowi := false
var _t0 := 0.0
var _czas := 0.0
var _u := Vector3(0, 0, 1)
var _o := Vector3(0, 0, 1)
var _nast := 2.0
var _etap := 0
var _bok := 0.0
var _bok_cel := 0.0
var _gl := Vector3.ZERO
var _akcent := 0.0


func _ready() -> void:
	if _usta.is_empty():
		_usta = JSON.parse_string(FileAccess.get_file_as_string("res://dzwiek/glosy/usta.txt"))
		_dane = JSON.parse_string(FileAccess.get_file_as_string("res://postacie/mimika.txt"))


func pokaz(id: String) -> void:
	if id == _id:
		return
	_id = id
	var f := "res://postacie/%s/" % id
	texture = load(f + "portret.webp")
	var d: Dictionary = _dane[id]
	_ustaw("mimika", load(f + "mimika.webp"))
	_ustaw("glebia", load(f + "glebia.webp"))
	_ustaw("usta", Vector4(d.usta[0], d.usta[1], d.usta[2], d.usta[3]))
	_ustaw("oczy", Vector4(d.oczy[0], d.oczy[1], d.oczy[2], d.oczy[3]))
	_ustaw("szyja", Vector2(d.szyja[0], d.szyja[1]))
	_u = Vector3(0, 0, 1)
	_o = Vector3(0, 0, 1)
	_etap = 0
	_nast = randf_range(1.2, 3.2)


func mow(kto: String, tekst: String) -> void:
	_nagranie = Lektor.wlaczony
	_slad = _usta.get(Lektor.skrot(kto, tekst), "") if _nagranie else ""
	if not _nagranie:
		for z in tekst.to_lower():
			_slad += str(LITERY.get(z, 1 if z.to_upper() != z else 0))
	_t0 = _czas
	_mowi = true


func schowaj() -> void:
	_mowi = false


func _ustaw(n: String, w: Variant) -> void:
	material.set_shader_parameter(n, w)


func _process(dt: float) -> void:
	if _id == "" or not is_visible_in_tree():
		sila = lerpf(sila, 0.0, minf(1.0, dt * 8.0))
		return
	_czas += dt
	_usta_teraz(dt)
	_powieki(dt)
	if randf() < dt * 0.35:
		_bok_cel = randf_range(-1.0, 1.0)
	_bok = lerpf(_bok, _bok_cel, minf(1.0, dt * 1.6))
	var z := _id.length() * 1.7
	var cel := Vector3(
			0.011 * sin(_czas * 0.47 + z) + 0.012 * _bok + 0.006 * sin(_czas * 2.3) * _akcent,
			0.006 * sin(_czas * 0.61 + z * 2.0) + (0.016 * (sila - 0.3) if _mowi else 0.0),
			0.014 * sin(_czas * 0.33 + z) + 0.016 * _bok)
	_gl = _gl.lerp(cel, minf(1.0, dt * 5.0))
	_ustaw("ust", Vector3(_u.x, _u.y, smoothstep(0.0, 1.0, _u.z)))
	_ustaw("oko", Vector3(_o.x, _o.y, smoothstep(0.0, 1.0, _o.z)))
	_ustaw("obrot", Vector2(_gl.x, _gl.y))
	_ustaw("skret", Vector2(_gl.z, 0.004 * sin(_czas * 0.9)))
	_ustaw("oddech", sin(_czas * 1.5))
	_ustaw("migot", 1.0 + 0.025 * sin(_czas * 1.9) * sin(_czas * 7.3))
	_ustaw("ziarno", float(int(_czas * 18.0) % 97))


func _usta_teraz(dt: float) -> void:
	var n := 0
	if _mowi:
		var i := -1
		if not _nagranie:
			i = int((_czas - _t0) * 15.0)
		elif Lektor.sekunda() >= 0.0:
			i = int((Lektor.sekunda() + 0.03) * 20.0)
		if i >= 0 and i < _slad.length():
			n = int(_slad[i])
	if n != int(_u.y):
		_u = Vector3(_u.y if _u.z > 0.5 else _u.x, n, 0.0)
	_u.z = minf(1.0, _u.z + dt * 15.0)
	sila = lerpf(sila, SILA[n], minf(1.0, dt * 10.0))
	_akcent = lerpf(_akcent, sila, minf(1.0, dt * 3.0))


func _do_oczu(n: int, etap: int, czas: float) -> void:
	_o = Vector3(_o.y, n, 0.0)
	_etap = etap
	_nast = czas


## Powieki zamykają się szybko i otwierają wolniej, czasem dwa razy z rzędu. Między mrugnięciami wzrok ucieka na bok.
func _powieki(dt: float) -> void:
	_nast -= dt
	_o.z = minf(1.0, _o.z + dt * (16.0 if int(_o.y) == 2 else 9.0))
	if _nast > 0.0:
		return
	match _etap:
		0: _do_oczu(1, 1, 0.05)
		1: _do_oczu(2, 2, 0.09)
		2: _do_oczu(1, 3, 0.07)
		3:
			_do_oczu(0, 0, 0.25 if randf() < 0.18 else randf_range(2.0, 5.6))
			if not _mowi and randf() < 0.3:
				_etap = 4
				_nast = randf_range(0.4, 1.4)
			elif _mowi and randf() < 0.35:
				_etap = 6
				_nast = 0.2
		4: _do_oczu(3 if randf() < 0.6 else 4, 5, randf_range(0.7, 1.8))
		6: _do_oczu(5, 5, randf_range(0.6, 1.1))   # uniesione brwi przy ważnym słowie
		_: _do_oczu(0, 0, randf_range(1.5, 4.0))
