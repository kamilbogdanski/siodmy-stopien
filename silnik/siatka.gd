class_name Siatka
extends Resource
## Siatka chodzenia po wnętrzu. Każde pole ma 10 na 10 cm i pamięta wysokość podłogi, dlatego działa też na schodach.

const POLE := 0.1
const PROG := 0.4  ## największa różnica wysokości między sąsiednimi polami

@export var x0: int  ## numer pierwszego pola w poziomie (świat X)
@export var y0: int  ## numer pierwszego pola w głąb (świat -Z)
@export var w: int
@export var h: int
@export var wysokosci: PackedFloat32Array  ## w metrach, wartość ujemna oznacza przeszkodę

var _gwiazda: AStar2D
var _zajete := {}  ## pola, na których stoją inne osoby


func pole(p: Vector3) -> int:
	var a := roundi(p.x / POLE) - x0
	var b := roundi(-p.z / POLE) - y0
	return -1 if a < 0 or b < 0 or a >= w or b >= h else b * w + a


func punkt(i: int) -> Vector3:
	return Vector3((i % w + x0) * POLE, wysokosci[i], -(i / w + y0) * POLE)


func wysokosc(p: Vector3) -> float:
	var i := pole(p)
	return -1.0 if i < 0 else wysokosci[i]


func wolne(i: int) -> bool:
	return i >= 0 and wysokosci[i] >= 0.0 and not _zajete.has(i)


## Zajmuje pola dookoła osób, żeby detektyw je omijał.
func omijaj(miejsca: PackedVector3Array, odstep: float) -> void:
	_przygotuj()
	for i in _zajete:
		_gwiazda.set_point_disabled(i, false)
	_zajete.clear()
	for m in miejsca:
		for i in wysokosci.size():
			if wysokosci[i] >= 0.0 and Vector2(m.x - punkt(i).x, m.z - punkt(i).z).length() < odstep:
				_zajete[i] = true
				_gwiazda.set_point_disabled(i, true)


## Najbliższe wolne pole. Różnica poziomów liczy się mocniej niż odległość w bok.
func najblizsze(p: Vector3) -> int:
	var naj := -1
	var d0 := INF
	for i in wysokosci.size():
		if not wolne(i):
			continue
		var q := punkt(i) - p
		q.y *= 1.5
		var d := q.length_squared()
		if d < d0:
			d0 = d
			naj = i
	return naj


## Wszystkie pola, do których da się dojść z miejsca p.
func osiagalne(p: Vector3) -> PackedInt32Array:
	_przygotuj()
	var s := pole(p)
	if not wolne(s):
		s = najblizsze(p)
	var byly := {s: true}
	var kolejka := PackedInt32Array([s])
	var k := 0
	while k < kolejka.size():
		for n in _gwiazda.get_point_connections(kolejka[k]):
			if not byly.has(n) and wolne(n):
				byly[n] = true
				kolejka.append(n)
		k += 1
	return kolejka


## Droga z miejsca p do pola cel, wygładzona do prostych odcinków.
func droga(p: Vector3, cel: int) -> PackedVector3Array:
	_przygotuj()
	var s := pole(p)
	if not wolne(s):
		s = najblizsze(p)
	var id := _gwiazda.get_id_path(s, cel)
	var wynik := PackedVector3Array()
	var a := 0
	while a < id.size() - 1:
		var b := mini(id.size() - 1, a + 30)
		while b > a + 1 and not prosto(punkt(id[a]), punkt(id[b])):
			b -= 1
		wynik.append(punkt(id[b]))
		a = b
	return wynik


## Czy między dwoma punktami można przejść po prostej.
func prosto(a: Vector3, b: Vector3) -> bool:
	var k := ceili(Vector2(b.x - a.x, b.z - a.z).length() / POLE * 2.0)
	var y := wysokosc(a)
	for i in range(1, k + 1):
		var p := a.lerp(b, float(i) / k)
		var n := wysokosc(p)
		if not wolne(pole(p)) or absf(n - y) > PROG:
			return false
		y = n
	return true


func _przygotuj() -> void:
	if _gwiazda:
		return
	_gwiazda = AStar2D.new()
	_gwiazda.reserve_space(wysokosci.size())
	for i in wysokosci.size():
		if wysokosci[i] >= 0.0:
			_gwiazda.add_point(i, Vector2(i % w, i / w))
	for i in wysokosci.size():
		if wysokosci[i] < 0.0:
			continue
		var x := i % w
		if x + 1 < w: _polacz(i, i + 1)
		if i + w < wysokosci.size():
			_polacz(i, i + w)
			if x + 1 < w and wysokosci[i + 1] >= 0.0 and wysokosci[i + w] >= 0.0: _polacz(i, i + w + 1)
			if x > 0 and wysokosci[i - 1] >= 0.0 and wysokosci[i + w] >= 0.0: _polacz(i, i + w - 1)


func _polacz(a: int, b: int) -> void:
	if wysokosci[b] >= 0.0 and absf(wysokosci[a] - wysokosci[b]) <= PROG:
		_gwiazda.connect_points(a, b)
