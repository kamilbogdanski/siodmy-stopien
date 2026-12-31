class_name Biegi
extends RefCounted
## Schody w jednym wnętrzu. Dla każdego biegu z góry wiadomo, na którym stopniu staje kolejna stopa.
## Opis biegu (w pliku sceny wnętrza, pole „biegi”): os: „x” albo „z”, znak: w którą stronę się wchodzi, od: krawędź
## pierwszego stopnia, krok: głębokość stopnia, n: ile stopni, dol: wysokość podłogi, wys: wysokość stopnia,
## bok: zakres szerokości. Wszystko w metrach, a „od” liczy się wzdłuż kierunku wchodzenia.

const PLASKO: Array[float] = [0.26, 0.42, 0.60]  ## odległości między stopami na podłodze tuż przed schodami i za nimi

var lista: Array[Dictionary] = []


func _init(opis: Array[Dictionary]) -> void:
	for o in opis:
		var b := o.duplicate()
		b.kier = Vector3(o.znak, 0, 0) if o.os == "x" else Vector3(0, 0, o.znak)
		var numery := PackedInt32Array()
		var stopy := PackedFloat32Array()
		for i in range(-4, int(o.n) + 3):
			var p: float = o.od + o.krok * (clampi(i, -1, o.n - 1) + 1) - 0.01
			for q in range(0, -1 - i):
				p -= PLASKO[q]
			for q in range(0, i - int(o.n) + 1):
				p += PLASKO[q]
			numery.append(i)
			stopy.append(p)
		b.numery = numery
		b.stopy = stopy
		lista.append(b)


static func gladko(a: float, b: float, x: float) -> float:
	x = clampf((x - a) / (b - a), 0.0, 1.0)
	return x * x * (3.0 - 2.0 * x)


static func wzdluz(b: Dictionary, p: Vector3) -> float:
	return p.dot(b.kier)


static func w_bok(b: Dictionary, p: Vector3) -> float:
	return p.z if b.os == "x" else p.x


static func wysokosc_stopnia(b: Dictionary, i: int) -> float:
	return b.dol + b.wys * clampi(i + 1, 0, b.n)


static func miejsce_stopy(b: Dictionary, i: int) -> float:
	return b.stopy[clampi(i - b.numery[0], 0, b.stopy.size() - 1)]


## Miejsce ciała przy i-tym kroku: trochę za stopą.
static func _cialo(b: Dictionary, j: int) -> float:
	return b.stopy[j] - 0.15


static func _odcinek(b: Dictionary, s: float) -> int:
	var j := 0
	while j < b.stopy.size() - 2 and s > _cialo(b, j + 1):
		j += 1
	return j


## Opis miejsca na schodach albo pusty słownik: b bieg, u numer kroku (ułamkowy), k siła prowadzenia stóp, y wysokość ciała.
func tu(p: Vector3) -> Dictionary:
	var wynik := {}
	for b in lista:
		var s := wzdluz(b, p)
		var q := w_bok(b, p)
		if q < b.bok.x or q > b.bok.y or s < _cialo(b, 0) or s > _cialo(b, b.stopy.size() - 1):
			continue
		var j := _odcinek(b, s)
		var u: float = b.numery[j] + (s - _cialo(b, j)) / (b.stopy[j + 1] - b.stopy[j])
		var k := gladko(-3.6, -2.4, u) * (1.0 - gladko(b.n + 0.6, b.n + 1.8, u))
		if k > wynik.get("k", 0.0):
			var i := floori(u)
			wynik = {b = b, u = u, k = k, y = lerpf(wysokosc_stopnia(b, i), wysokosc_stopnia(b, i + 1), u - i)}
	return wynik


## Wysokość podłogi albo stopnia dokładnie pod punktem.
func pod(p: Vector3, siatka: Siatka, zastepczo: float) -> float:
	for b in lista:
		var s := wzdluz(b, p)
		var q := w_bok(b, p)
		if q < b.bok.x - 0.1 or q > b.bok.y + 0.1 or s < b.od - 0.2 or s > b.od + b.krok * b.n + 0.2:
			continue
		return wysokosc_stopnia(b, floori((s - b.od) / b.krok))
	var y := siatka.wysokosc(p)
	return zastepczo if y < 0.0 else y


## Tempo marszu: na płaskim zwykłe, na schodach jeden stopień na krok.
func tempo(p: Vector3, kierunek: Vector3, zwykle: float) -> float:
	var h := tu(p)
	if h.is_empty():
		return zwykle
	var b: Dictionary = h.b
	var j := clampi(floori(h.u) - b.numery[0], 0, b.stopy.size() - 2)
	kierunek.y = 0.0
	var c := absf(kierunek.normalized().dot(b.kier))
	var v: float = lerpf(1.9, 3.3, h.k) * (b.stopy[j + 1] - b.stopy[j])
	return lerpf(zwykle, minf(zwykle, v), h.k * gladko(0.3, 0.8, c))
