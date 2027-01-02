class_name Postac
extends Node3D
## Postać: nagrany ruch, obracanie się, spojrzenie za przedmiotem, poza do latarki i światło w dłoni.
## Modele i ruch pochodzą z Microsoft Rocketbox (licencja MIT).

@export var id := ""
@export var dlugosc_kroku := 1.595  ## ile metrów przechodzi w jednym cyklu chodu
@export var czas_kroku := 1.067

var predkosc := 0.0
var mowi := false
var latarka := false
var poza := "stoi"      ## stoi, siedzi, pcha, spada, lezy
var kat := 0.0          ## w którą stronę patrzy, 0 to przód świata (+Z)
var kat_cel := 0.0
var przechyl := 0.0
var spojrzenie := NAN   ## kąt głowy względem ciała
var wpatrzony := true   ## czy odwraca się do detektywa
var faza := 0.0
var slucha := false      ## słucha w rozmowie i czasem przytakuje
var glos := 0.0         ## siła głosu w tej chwili, od ust na portrecie
var sila_reki := 0.0

var _m := {chod = 0.0, mowa = 0.0, reka = 0.0}
var _poza := ""
var _u := NAN           ## numer stopnia w poprzedniej klatce
var _eksp := 0.0
var _obrot := 0.0       ## prędkość obracania się
var _vg := 0.0          ## prędkość obrotu głowy
var _v0 := 0.0
var _rozped := 0.0
var _przechyl := 0.0
var _kiw := 0.0
var _t := randf() * 100.0
var _mat: ShaderMaterial

@onready var drzewo: AnimationTree = $Ruch
@onready var glowa: Node = get_node_or_null("Model/Szkielet/Skeleton3D/Glowa")
@onready var stopy: Stopy = get_node_or_null("Model/Szkielet/Skeleton3D/Stopy")
@onready var lampa: Node3D = find_child("Lampa", true, false)
@onready var koniec_lampy: Node3D = find_child("Wylot", true, false)


func _ready() -> void:
	var a: AnimationPlayer = $Model/AnimationPlayer
	for n in a.get_animation_list():
		a.get_animation(n).loop_mode = Animation.LOOP_LINEAR
	_mat = _cialo().material_override
	drzewo.active = true
	drzewo.advance(randf() * 9.0)
	if lampa:
		lampa.visible = false
	if stopy:
		stopy.przygotuj(_cialo())


func _cialo() -> MeshInstance3D:
	return find_child("Cialo", true, false)


func ustaw(p: Vector3, k := 0.0) -> Postac:
	position = p
	kat = k
	kat_cel = k
	_obrot = 0.0
	return self


func patrz_na(p: Vector3) -> void:
	kat_cel = atan2(p.x - position.x, p.z - position.z)


func przod() -> Vector3:
	return Vector3(sin(kat), 0, cos(kat))


## Uproszczona sylwetka: [początek, koniec, promień] dla nóg, tułowia i głowy.
func kapsuly() -> Array:
	var sz: Skeleton3D = $Model/Szkielet/Skeleton3D
	var k := func(n: String) -> Vector3:
		return sz.global_transform * sz.get_bone_global_pose(sz.find_bone(n)).origin
	var m: Vector3 = k.call("Pelvis")
	var g: Vector3 = k.call("Head")
	return [[k.call("L Foot"), m, 0.085], [k.call("R Foot"), m, 0.085], [m, m.lerp(g, 0.78), 0.17], [g, g + (g - m).normalized() * 0.12, 0.115]]


func warstwa(nr: int) -> void:
	_cialo().layers = 1 << (nr - 1)


## Zwraca true, gdy stopa właśnie dotknęła podłogi.
func tik(dt: float, wnetrze: Wnetrze) -> bool:
	# obrót jak na sprężynie: ciało rusza łagodnie i łagodnie hamuje
	_obrot += (wrapf(kat_cel - kat, -PI, PI) * 100.0 - 20.0 * _obrot) * dt
	kat += _obrot * dt
	if poza == "lezy":
		basis = Basis(Vector3.UP, kat) * Basis(Vector3.RIGHT, -PI / 2)
	else:
		basis = Basis(Vector3.BACK, przechyl) * Basis(Vector3.UP, kat)
	_m.chod = lerpf(_m.chod, (clampf(predkosc / 0.9, 0.45, 1.0) if is_nan(_u) else 1.0) if predkosc > 0.0 else 0.0, minf(1.0, dt * 7.0))
	_m.mowa = lerpf(_m.mowa, 1.0 if mowi and predkosc == 0.0 else 0.0, minf(1.0, dt * 3.5))
	_m.reka = lerpf(_m.reka, 1.0 if latarka else 0.0, minf(1.0, dt * 7.0))
	sila_reki = _m.reka
	drzewo.set("parameters/chod/blend_amount", _m.chod)
	drzewo.set("parameters/mowa/blend_amount", _m.mowa)
	drzewo.set("parameters/reka/blend_amount", _m.reka * 0.96)
	var tempo := predkosc * czas_kroku / dlugosc_kroku
	if stopy:
		stopy.miejsce = wnetrze.schody.tu(position) if poza == "stoi" else {}
		stopy.biegi = wnetrze.schody
		stopy.siatka = wnetrze.siatka
		stopy.idzie = _m.chod
		$Plama.visible = stopy.miejsce.get("k", 0.0) < 0.3
		if predkosc > 0.0 and not stopy.miejsce.is_empty():
			# na schodach fazę chodu wyznaczają stopnie
			var gdzie: float = drzewo.get("parameters/k_idzie/current_position") / czas_kroku * TAU
			var o := stopy.poprawka_fazy(gdzie, kat)
			if o != 0.0:
				# tempo stopni plus poprawka, dzięki temu ręce nie spóźniają się za nogami
				var stopnie := 0.0 if is_nan(_u) else minf(absf(stopy.miejsce.u - _u), 0.5) / 2.0 / maxf(dt, 0.001) * czas_kroku
				tempo = lerpf(tempo, clampf(stopnie + o / TAU * czas_kroku * 10.0, -2.0, 6.0), stopy.miejsce.k)
		_u = stopy.miejsce.get("u", NAN)
	drzewo.set("parameters/tempo/scale", tempo)
	if poza != _poza:
		_poza = poza
		drzewo.set("parameters/poza/transition_request", poza)
	if glowa:
		var c := 0.0 if is_nan(spojrzenie) or poza == "lezy" else clampf(spojrzenie, -0.95, 0.95)
		_vg += ((c - glowa.kat) * 42.0 - 13.0 * _vg) * dt
		glowa.kat += _vg * dt
		_zycie(dt)
	if lampa:
		lampa.visible = _m.reka > 0.35
	# Ekspozycja: jasne miejsca nie przepalają twarzy, ciemne nie zamieniają jej w plamę.
	var s := wnetrze.swiatlo_w(global_position + Vector3(0, 1.3, 0))
	var e := 3.1 / (1.0 + s * 1.0) * lerpf(0.25, 1.0, wnetrze.jasnosc)
	_eksp = e if _eksp == 0.0 else lerpf(_eksp, e, minf(1.0, dt * 6.0))
	_mat.set_shader_parameter("ekspozycja", _eksp)
	_mat.set_shader_parameter("otoczenie", Vector3(0.05, 0.08, 0.1) * wnetrze.jasnosc)
	var przed := sin(faza)
	if stopy and stopy.kr > 0.5:
		faza = (float(stopy.miejsce.get("u", 0.0)) - 0.5) * PI
	else:
		faza += dt * predkosc / dlugosc_kroku * TAU
	return predkosc > 0.0 and signf(przed) != signf(sin(faza))


## Drobny ruch, którego nie ma w nagraniu: oddech, przechył w zakręcie, pochylenie przy ruszaniu, kiwanie głową.
func _zycie(dt: float) -> void:
	_t += dt
	_rozped = lerpf(_rozped, clampf((predkosc - _v0) / maxf(dt, 0.004) / 4.0, -1.0, 1.0), minf(1.0, dt * 6.0))
	_v0 = predkosc
	_przechyl = lerpf(_przechyl, clampf(-_obrot * 0.035, -0.09, 0.09) * _m.chod, minf(1.0, dt * 5.0))
	var k := (glos if mowi else 0.0) * 0.11 * float(_m.mowa)
	if slucha:
		k += 0.045 * maxf(0.0, sin(_t * 1.9) * sin(_t * 0.43))
	_kiw = lerpf(_kiw, k, minf(1.0, dt * 8.0))
	glowa.wlaczone = poza != "lezy" and poza != "spada"
	glowa.pochyl = 0.016 * sin(_t * 1.55) * (1.0 - _m.chod * 0.6) + _rozped * 0.07 + _m.chod * 0.02
	glowa.bok = _przechyl + 0.018 * sin(_t * 0.37) * (1.0 - _m.chod)
	glowa.kiw = _kiw
