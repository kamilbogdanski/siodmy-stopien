class_name Gra
extends Node3D
## Serce gry: ładuje wnętrza, prowadzi detektywa, kamerę i latarkę, uruchamia sceny z folderu fabula.
## Każda scena to zwykła funkcja z „await”, więc fabułę czyta się po kolei, z góry na dół.

const SZYBKOSC := 1.5        ## metry na sekundę
const ODSTEP := 0.55         ## tak blisko (w metrach) detektyw podchodzi do innych osób, dalej je omija
const ZASIEG := 1.3          ## z jakiej odległości podświetla się kropka
const AZYMUT := PI / 4.0
const WZNIESIENIE := deg_to_rad(38.0)
const PRAWO := Vector3(cos(AZYMUT), 0, -sin(AZYMUT))
const WSTECZ := Vector3(sin(AZYMUT) * cos(WZNIESIENIE), sin(WZNIESIENIE), cos(AZYMUT) * cos(WZNIESIENIE))

## Kropka na ekranie: przedmiot, przejście albo rozmówca.
class Cel:
	var id := ""
	var podpis := ""
	var miejsce := Vector3.ZERO
	var stan_przy := Vector3.ZERO
	var przejscie := ""
	var wyjscie := false  ## kropka jak przy przejściu, także gdy dokąd, wybiera gracz
	var ukryty := false
	var odkryty := false
	var obejrzany := false
	var osoba: Postac
	var akcja: Callable
	var swieci := 0.0
	func widoczny() -> bool:
		return not ukryty or odkryty

var wnetrze: Wnetrze
var bohater: Postac
var osoby := {}              ## identyfikator -> Postac
var cele: Array[Cel] = []
var najblizszy: Cel
var zajety := 0              ## większe od zera, gdy trwa scena albo otwarty jest ekran
var ciemno := false          ## awaria światła
var swiatlo_wlaczone := false
var skupienie: Variant = null ## Node3D albo Vector3, na co patrzy kamera w rozmowie
var czeka := false           ## true przed startem gry (czołówka i menu)

var _droga := PackedVector3Array()
var _po_dojsciu := Callable()
var _pola := PackedInt32Array()
var _przesuniecie := Vector2.ZERO
var _zblizenie := 1.0
var _szer := 11.2
var _srodek := Vector3.ZERO
var _podniesienie := 0.0
var _od_razu := true
var _najazd := 0.0          ## w rozmowie kamera powoli się zbliża
var _nacisk: Variant = null  ## [pozycja, czas, czy przeciąganie, czy prowadzenie]
var _znak := 0.0
var _sredni := 0.016
var _wolno := -60
var _jakosc := 1.0
var _pochyl := 0.15
var _czas := 0.0
var _tempo := SZYBKOSC      ## bieżąca prędkość marszu, na schodach mniejsza
var _gora := WSTECZ.cross(PRAWO)

@onready var kamera: Camera3D = $Kamera
@onready var latarka: SpotLight3D = $Latarka
@onready var snop: MeshInstance3D = $Snop
@onready var znacznik: MeshInstance3D = $Znacznik
@onready var ui: Interfejs = $Interfejs
@onready var fabula: Fabula = $Fabula


func _ready() -> void:
	kamera.basis = Basis(PRAWO, _gora, WSTECZ)
	if RenderingServer.get_current_rendering_method() == "gl_compatibility":
		get_window().msaa_3d = Viewport.MSAA_2X
	fabula.przygotuj(self, ui)
	ui.g = self
	czeka = true
	if not OS.get_cmdline_user_args().has("--test"):
		$Czolowka.start(self)
	else:
		$Czolowka.queue_free()


## Zaczyna nową grę albo wczytuje zapis i pokazuje pierwsze wnętrze.
func zacznij(od_nowa: bool) -> void:
	if od_nowa or not Stan.wczytaj():
		Stan.nowa_gra()
	czeka = false
	await idz_do(Stan.pokoj, true)


# ── wnętrza ──────────────────────────────────────────────────────────────

func idz_do(id: String, cicho := false) -> void:
	blokuj(true)
	await ui.zaslona(true)
	var skad := Stan.pokoj
	if not cicho and id != skad:
		Dzwiek.graj("drzwi", 3.0)
	Stan.pokoj = id
	wczytaj_wnetrze(id)
	if bohater == null:
		bohater = stworz_postac("tomasz")
	var w := wnetrze.wejscie(skad)
	bohater.poza = "stoi"
	bohater.ustaw(w.position, w.rotation.y)
	_droga.clear()
	_znak = 0.0
	_przesuniecie = Vector2.ZERO
	_od_razu = true
	ciemno = false
	_pola = PackedInt32Array()
	Dzwiek.pokoj(id)
	Lektor.mow("I", fabula.nazwa(id))
	odswiez()
	Stan.zapisz()
	await Stan.czekaj(0.12)
	await ui.zaslona(false)
	blokuj(false)
	await scena(fabula.miejsca[id].wejscie)


func wczytaj_wnetrze(id: String) -> void:
	for k in osoby:
		osoby[k].queue_free()
	osoby.clear()
	cele.clear()
	najblizszy = null
	if wnetrze:
		wnetrze.queue_free()
	wnetrze = load("res://scenografia/%s/%s.tscn" % [id, id]).instantiate()
	add_child(wnetrze)


func stworz_postac(id: String) -> Postac:
	var p: Postac = load("res://postacie/%s/%s.tscn" % [id, id]).instantiate()
	add_child(p)
	return p


## Odświeża kropki, ludzi i podpowiedź celu. Woła się samo po każdej scenie.
func odswiez() -> void:
	if wnetrze == null:
		return
	var miejsce: Miejsce = fabula.miejsca[Stan.pokoj]
	var ludzie := miejsce.ludzie()
	var sa := ludzie.map(func(o): return o.id)
	for k in osoby.keys():
		if not sa.has(k):
			osoby[k].queue_free()
			osoby.erase(k)
	for o in ludzie:
		if osoby.has(o.id):
			continue
		var m: Marker3D = wnetrze.osoby.get_node(o.id)
		var q := stworz_postac(o.id).ustaw(m.position, m.rotation.y)
		q.poza = o.get("poza", "stoi")
		q.wpatrzony = o.get("wpatrzony", true)
		osoby[o.id] = q
	wnetrze.siatka.omijaj(PackedVector3Array(osoby.values().map(func(o): return o.position)), ODSTEP)
	_pola.clear()
	var odkryte := {}
	for c in cele:
		if c.odkryty:
			odkryte[c.id] = true
	cele.clear()
	for m: Punkt in wnetrze.punkty.get_children():
		if not miejsce.dostepny(m.name):
			continue
		var c := Cel.new()
		c.id = m.name
		c.podpis = m.podpis
		c.miejsce = m.global_position
		c.stan_przy = m.stan_przy
		c.przejscie = m.przejscie
		c.wyjscie = m.wyjscie or m.przejscie != ""
		c.ukryty = m.ukryty
		c.obejrzany = Stan.fakt("widziane_%s_%s" % [Stan.pokoj, m.name])
		c.odkryty = m.ukryty and (odkryte.has(c.id) or c.obejrzany)
		c.akcja = Callable(miejsce, "punkt_" + m.name)
		cele.append(c)
	for o in ludzie:
		if not o.has("rozmowa"):
			continue
		var c := Cel.new()
		c.id = "osoba_" + o.id
		c.podpis = o.podpis
		c.osoba = osoby[o.id]
		c.stan_przy = wnetrze.osoby.get_node(o.id).get_meta("stan_przy", Vector3.INF)
		c.akcja = o.rozmowa
		cele.append(c)
	ui.odswiez_naglowek()
	ui.nowe_miejsca(fabula.nowe_miejsca())


# ── sceny ────────────────────────────────────────────────────────────────

func blokuj(tak: bool) -> void:
	zajety = maxi(0, zajety + (1 if tak else -1))
	if tak:
		_droga.clear()
		_po_dojsciu = Callable()


## Odgrywa scenę z fabuły, a potem sprząta okno rozmowy i zapisuje grę.
func scena(f: Callable) -> void:
	blokuj(true)
	await f.call()
	ui.zamknij_rozmowe()
	skupienie = null
	blokuj(false)
	odswiez()
	Stan.zapisz()


func uzyj(c: Cel) -> void:
	if zajety:
		return
	_przesuniecie = Vector2.ZERO
	var p := c.stan_przy
	if c.osoba and p == Vector3.INF:
		p = c.osoba.position + c.osoba.przod() * 0.8
	idz(wnetrze.siatka.najblizsze(p), func():
		bohater.patrz_na(_miejsce(c))
		if c.osoba == null:
			Stan.fakty["widziane_%s_%s" % [Stan.pokoj, c.id]] = true
			c.obejrzany = true
		if c.przejscie != "":
			idz_do(c.przejscie)
		else:
			scena(c.akcja))


# ── chodzenie ────────────────────────────────────────────────────────────

func idz(pole: int, potem := Callable()) -> void:
	_droga = wnetrze.siatka.droga(bohater.position, pole)
	_po_dojsciu = potem
	if _droga.is_empty() and potem.is_valid():
		_po_dojsciu = Callable()
		potem.call()


func _kliknij_podloge(ekran: Vector2, znak := true) -> void:
	var s := wnetrze.siatka
	if _pola.is_empty():
		_pola = s.osiagalne(bohater.position)
	var traf := _traf(ekran)
	var naj := -1
	var d0 := INF
	for i in _pola:
		var p := s.punkt(i)
		var d: float
		if traf != Vector3.INF:
			var y := absf(p.y - traf.y)
			d = Vector2(p.x - traf.x, p.z - traf.z).length() + y * (0.1 if y < 0.3 else 0.45)
		else:
			d = kamera.unproject_position(p).distance_to(ekran)
		if d < d0:
			d0 = d
			naj = i
	if naj < 0:
		return
	_przesuniecie = Vector2.ZERO
	var cel := s.punkt(naj)
	var patrz := traf if traf != Vector3.INF else cel
	idz(naj, func():
		if Vector2(patrz.x - bohater.position.x, patrz.z - bohater.position.z).length() > 0.16:
			bohater.patrz_na(patrz))
	if znak:
		znacznik.position = cel + Vector3(0, 0.03, 0)
		_znak = 1.0


func _traf(ekran: Vector2) -> Vector3:
	var a := kamera.project_ray_origin(ekran)
	var q := PhysicsRayQueryParameters3D.create(a, a + kamera.project_ray_normal(ekran) * 100.0)
	q.hit_back_faces = true
	var w := get_world_3d().direct_space_state.intersect_ray(q)
	return w.position if w else Vector3.INF


func _klawisze(dt: float) -> float:
	var k := Vector2(
			float(Input.is_physical_key_pressed(KEY_D) or Input.is_physical_key_pressed(KEY_RIGHT)) - float(Input.is_physical_key_pressed(KEY_A) or Input.is_physical_key_pressed(KEY_LEFT)),
			float(Input.is_physical_key_pressed(KEY_W) or Input.is_physical_key_pressed(KEY_UP)) - float(Input.is_physical_key_pressed(KEY_S) or Input.is_physical_key_pressed(KEY_DOWN)))
	if k == Vector2.ZERO:
		return 0.0
	_droga.clear()
	_po_dojsciu = Callable()
	var v := (PRAWO * k.x + Vector3(-sin(AZYMUT), 0, -cos(AZYMUT)) * k.y).normalized()
	for q: Vector3 in [v, Vector3(v.x, 0, 0), Vector3(0, 0, v.z)]:
		if q.length() < 0.01:
			continue
		_zmien_tempo(q, dt)
		var y := wnetrze.siatka.wysokosc(bohater.position + q * _tempo * dt * 2.0)
		var o := _do_osoby(bohater.position + q * _tempo * dt)
		if y >= 0.0 and absf(y - bohater.position.y) < 0.45 and (o > ODSTEP or o > _do_osoby(bohater.position)):
			bohater.position += q * _tempo * dt
			bohater.kat_cel = atan2(q.x, q.z)
			return _tempo
	return 0.0


## Odległość do najbliższej innej osoby, w poziomie.
func _do_osoby(p: Vector3) -> float:
	var d := INF
	for o: Postac in osoby.values():
		d = minf(d, Vector2(p.x - o.position.x, p.z - o.position.z).length())
	return d


func _po_drodze(dt: float) -> float:
	if _droga.is_empty():
		return 0.0
	_zmien_tempo(_droga[0] - bohater.position, dt)
	# zwalnia przed celem
	var zostalo := Vector2(_droga[0].x - bohater.position.x, _droga[0].z - bohater.position.z).length()
	for i in range(1, _droga.size()):
		if zostalo > 0.6:
			break
		zostalo += Vector2(_droga[i].x - _droga[i - 1].x, _droga[i].z - _droga[i - 1].z).length()
	var v_teraz := minf(_tempo, 0.32 + 1.4 * sqrt(minf(1.0, zostalo / 0.7)))
	var s := v_teraz * dt * (60.0 if Stan.szybko else 1.0)
	while s > 0.0 and not _droga.is_empty():
		var c := _droga[0]
		var d := Vector2(c.x - bohater.position.x, c.z - bohater.position.z)
		if d.length() > 0.005:
			bohater.kat_cel = atan2(d.x, d.y)
		if d.length() <= s:
			s -= d.length()
			bohater.position = Vector3(c.x, bohater.position.y, c.z)
			_droga.remove_at(0)
		else:
			var v := d.normalized() * s
			bohater.position += Vector3(v.x, 0, v.y)
			s = 0.0
	if _droga.is_empty() and _po_dojsciu.is_valid():
		var f := _po_dojsciu
		_po_dojsciu = Callable()
		f.call()
	return v_teraz


func _zmien_tempo(kierunek: Vector3, dt: float) -> void:
	var cel := wnetrze.schody.tempo(bohater.position, kierunek, SZYBKOSC)
	_tempo = lerpf(_tempo if bohater.predkosc > 0.0 else 0.35, cel, minf(1.0, dt * 4.5))


# ── klatka ───────────────────────────────────────────────────────────────

func _process(delta: float) -> void:
	var dt := minf(delta, 0.05)
	_czas += dt
	if wnetrze == null or bohater == null:
		return
	var v := 0.0
	if zajety == 0:
		v = _klawisze(dt)
		_prowadz()
	if v == 0.0:
		v = _po_drodze(dt)
	if bohater.poza == "stoi":
		var y := wnetrze.siatka.wysokosc(bohater.position)
		var h := wnetrze.schody.tu(bohater.position)
		if not h.is_empty():
			y = lerpf(h.y if y < 0.0 else y, h.y, Biegi.gladko(0.0, 0.5, h.k))
		if y >= 0.0:
			bohater.position.y = lerpf(bohater.position.y, y, minf(1.0, dt * 12.0))
	bohater.predkosc = v
	bohater.latarka = swiatlo_wlaczone
	_spojrz(v)
	if bohater.tik(dt, wnetrze):
		Dzwiek.krok(Stan.pokoj)
	for o: Postac in osoby.values():
		_sledz(o)
		o.tik(dt, wnetrze)
	wnetrze.tik(dt, ciemno)
	wnetrze.cienie([bohater] + osoby.values())
	if wnetrze.proste:
		_pilnuj_plynnosci(dt)
	_kamera(dt)
	_swiec(dt)
	_szukaj(dt)
	_znak = maxf(0.0, _znak - dt * (0.5 if not _droga.is_empty() else 2.0))
	znacznik.scale = Vector3.ONE * (1.1 + 0.4 * sin(_czas * 5.0))
	znacznik.material_override.set_shader_parameter("widac", minf(0.9, _znak * 2.0))


## Najpierw idzie za detektywem wzrokiem, a całym ciałem odwraca się dopiero przy dużym kącie.
func _sledz(o: Postac) -> void:
	o.spojrzenie = NAN
	o.slucha = false
	o.glos = ui.sila_glosu()
	if o.position.distance_to(bohater.position) > 2.0:
		return
	o.slucha = ui.rozmowa_otwarta and not o.mowi
	var k := _kat_do(o, bohater.position)
	if absf(k) < 1.9:
		o.spojrzenie = k
	if o.wpatrzony and (absf(k) > 0.8 or (ui.rozmowa_otwarta and absf(k) > 0.3)):
		o.patrz_na(bohater.position)


func _kat_do(o: Postac, p: Vector3) -> float:
	return wrapf(atan2(p.x - o.position.x, p.z - o.position.z) - o.kat, -PI, PI)


func _spojrz(v: float) -> void:
	bohater.glos = ui.sila_glosu()
	bohater.spojrzenie = NAN
	if najblizszy and v == 0.0 and zajety == 0:
		var q := _miejsce(najblizszy) - bohater.position
		var k := wrapf(atan2(q.x, q.z) - bohater.kat, -PI, PI)
		if absf(k) < 1.7:
			bohater.spojrzenie = k
	# w rozmowie patrzy na rozmówcę, w marszu najpierw głowa skręca tam, dokąd idzie
	var cel: Variant = null
	if ui.rozmowa_otwarta and is_instance_valid(skupienie) and skupienie is Node3D:
		cel = skupienie.position
	elif v > 0.0 and _droga.size() > 1:
		cel = _droga[mini(3, _droga.size() - 1)]
	if cel != null and cel.distance_to(bohater.position) > 0.1:
		var k := _kat_do(bohater, cel)
		if absf(k) < 1.9:
			bohater.spojrzenie = k * (1.0 if ui.rozmowa_otwarta else 0.7)


func _kamera(dt: float) -> void:
	var okno := get_viewport().get_visible_rect().size
	var ar := okno.x / okno.y
	var baza := 5.3 if ar < 0.8 else 8.4 if ar < 1.2 else 11.2
	var r := wnetrze.rozmiar
	var rozmowa := zajety > 0 and ui.rozmowa_otwarta
	_najazd = minf(1.0, _najazd + dt / 24.0) if rozmowa else 0.0
	_szer = lerpf(_szer, minf(baza * _zblizenie * (0.84 - 0.1 * _najazd if rozmowa else 1.0), minf(r.x, r.y * ar)), 1.0 if _od_razu else minf(1.0, dt * 2.6))
	var wys := _szer / ar
	var t: Vector3 = bohater.position
	if is_instance_valid(skupienie) and skupienie is Node3D:
		t = skupienie.position
	elif skupienie is Vector3:
		t = skupienie
	elif bohater.predkosc > 0.0:
		t += bohater.przod() * bohater.predkosc * 0.22   # wyprzedza idącego detektywa
	var w := t + Vector3(0, 0.8, 0) - wnetrze.srodek
	var m := Vector2(maxf(0, r.x - _szer), maxf(0, r.y - wys)) / 2.0
	var u := clampf(w.dot(PRAWO) + _przesuniecie.x, -m.x, m.x)
	var g := clampf(w.dot(_gora) + _przesuniecie.y, -m.y, m.y)
	_srodek = _srodek.lerp(wnetrze.srodek + PRAWO * u + _gora * g, 1.0 if _od_razu else minf(1.0, dt * (2.6 if skupienie != null else 3.8)))
	_podniesienie = lerpf(_podniesienie, -wys / 2.0 * 0.26 if ui.rozmowa_otwarta else 0.0, 1.0 if _od_razu else minf(1.0, dt * 5.0))
	_od_razu = false
	kamera.size = _szer
	# kamera jak na ramieniu operatora
	var dr := _szer / 112.0
	var drga := PRAWO * dr * (0.26 * sin(_czas * 0.41) + 0.1 * sin(_czas * 1.09 + 2.0)) + _gora * dr * (0.2 * sin(_czas * 0.53 + 1.0) + 0.09 * sin(_czas * 1.27))
	kamera.position = _srodek + _gora * _podniesienie + WSTECZ * 50.0 + drga


## Światło i snop są przypięte do latarki w dłoni, a celują tam, gdzie patrzy detektyw.
func _swiec(dt: float) -> void:
	latarka.light_energy = lerpf(latarka.light_energy, 7.0 if swiatlo_wlaczone else 0.0, minf(1.0, dt * 10.0))
	latarka.visible = latarka.light_energy > 0.05
	snop.visible = latarka.visible and bohater.sila_reki > 0.6
	if not latarka.visible or bohater.koniec_lampy == null:
		return
	var cel := 0.15
	for c in cele:
		if c.ukryty and not c.odkryty and widzi(c.miejsce):
			cel = c.miejsce.y - bohater.position.y
	_pochyl = lerpf(_pochyl, cel, minf(1.0, dt * 3.0))
	var p := bohater.koniec_lampy.global_position
	var q := p + bohater.przod() * (2.0 if _pochyl > 0.4 else 1.3)
	q.y = bohater.position.y + _pochyl + (0.035 * sin(bohater.faza * 2.0) if bohater.predkosc > 0.0 else 0.0)
	latarka.global_position = p
	latarka.look_at(q)
	snop.global_position = p
	snop.look_at(q)
	var d := p.distance_to(q)
	snop.scale = Vector3(d * 0.3, d * 0.3, d)
	snop.material_override.set_shader_parameter("sila", (0.3 if wnetrze.proste else 0.17) * latarka.light_energy / 7.0)


## W przeglądarce: obraz 3D ma najwyżej ok. 2 mln pikseli, a gdy gra zwalnia, jeszcze mniej. Napisy zostają ostre.
func _pilnuj_plynnosci(dt: float) -> void:
	var w := get_window()
	var pelna := minf(1.0, sqrt(2.0e6 / maxf(1.0, w.size.x * w.size.y)))
	if dt < 0.25:
		_sredni = lerpf(_sredni, dt, 0.05)
	_wolno = _wolno + 1 if _sredni > 0.0215 else maxi(0, _wolno - 1)
	if _wolno > 25 and _jakosc > 0.5:
		_jakosc *= 0.85
		_wolno = -40
		_sredni = 0.016
	var s := maxf(0.4, pelna * _jakosc)
	if absf(w.scaling_3d_scale - s) > 0.005:
		w.scaling_3d_scale = s


func widzi(p: Vector3) -> bool:
	var q := p - bohater.position
	var d := Vector2(q.x, q.z).length()
	var k := absf(wrapf(atan2(q.x, q.z) - bohater.kat, -PI, PI))
	return absf(q.y) < 3.0 and (d < 0.6 or (d < 3.2 and k < 0.42))


## Sprawdza, co odkryła latarka i która kropka jest najbliżej.
func _szukaj(dt: float) -> void:
	najblizszy = null
	var d0 := ZASIEG
	for c in cele:
		if c.ukryty and not c.odkryty:
			c.swieci = c.swieci + dt if swiatlo_wlaczone and widzi(c.miejsce) else 0.0
			if c.swieci > 0.35:
				c.odkryty = true
				Dzwiek.graj("znalezione")
				ui.dymek("Latarka coś odkryła")
			else:
				continue
		var q := _miejsce(c) - bohater.position
		var d := Vector2(q.x, q.z).length()
		if d < d0 and absf(q.y) < 2.2:
			d0 = d
			najblizszy = c


func _miejsce(c: Cel) -> Vector3:
	return c.osoba.position + Vector3(0, 2.1, 0) if is_instance_valid(c.osoba) else c.miejsce


func na_ekranie(c: Cel) -> Vector2:
	return kamera.unproject_position(_miejsce(c))


# ── sterowanie ───────────────────────────────────────────────────────────

func przelacz_latarke() -> void:
	swiatlo_wlaczone = not swiatlo_wlaczone
	Dzwiek.graj("klik", 6.0)
	ui.odswiez_naglowek()


func _unhandled_input(e: InputEvent) -> void:
	if czeka or wnetrze == null:
		return
	if e is InputEventMouseButton:
		if e.button_index == MOUSE_BUTTON_WHEEL_UP and e.pressed:
			_zblizenie = clampf(_zblizenie * 0.92, 0.6, 1.6)
		elif e.button_index == MOUSE_BUTTON_WHEEL_DOWN and e.pressed:
			_zblizenie = clampf(_zblizenie * 1.08, 0.6, 1.6)
		elif e.button_index == MOUSE_BUTTON_LEFT:
			if e.pressed:
				_nacisk = [e.position, _czas, false, false]
			elif _nacisk != null:
				var n: Array = _nacisk
				_nacisk = null
				if zajety or n[2] or n[3]:
					return
				var c := ui.kropka_pod(e.position)
				if c:
					uzyj(c)
				else:
					_kliknij_podloge(e.position)
	elif e is InputEventMouseMotion and _nacisk != null:
		if not _nacisk[3] and (_nacisk[2] or e.position.distance_to(_nacisk[0]) > 14.0):
			_nacisk[2] = true
			var s := _szer / get_viewport().get_visible_rect().size.x
			_przesuniecie += Vector2(-e.relative.x, e.relative.y) * s
		_nacisk[0] = e.position if _nacisk[3] else _nacisk[0]
	elif e is InputEventMagnifyGesture:
		_zblizenie = clampf(_zblizenie / e.factor, 0.6, 1.6)
	elif e is InputEventKey and e.pressed and not e.echo and zajety == 0:
		if e.physical_keycode == KEY_F:
			przelacz_latarke()
		elif e.keycode == KEY_C and Lektor.wlaczony:
			Lektor.mow("I", fabula.nazwa(Stan.pokoj))
			Lektor.dopowiedz("I", "Teraz: " + fabula.dziennik.cel())
		elif e.keycode in [KEY_ENTER, KEY_SPACE, KEY_E] and najblizszy:
			uzyj(najblizszy)


## Przytrzymany przycisk myszy prowadzi detektywa za kursorem.
func _prowadz() -> void:
	if _nacisk == null or _nacisk[2] or _czas - _nacisk[1] < 0.26:
		return
	if not _nacisk[3] and ui.kropka_pod(_nacisk[0]):
		return
	_nacisk[3] = true
	_nacisk[1] = _czas - 0.1
	_kliknij_podloge(_nacisk[0])
