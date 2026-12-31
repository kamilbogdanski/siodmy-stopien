class_name Stopy
extends SkeletonModifier3D
## Stawia stopy detektywa na stopniach. Każdy but ląduje na konkretnym stopniu i stoi na nim, aż ciało przejdzie dalej.
## Działa po nagranym ruchu: obniża biodra, zgina kolana i ustawia podeszwy równolegle do stopnia.

const NOGI := [["L Thigh", "L Calf", "L Foot", "L Toe0"], ["R Thigh", "R Calf", "R Foot", "R Toe0"]]
const FAZA_L := -0.2  ## faza chodu, w której lewa stopa stoi pod ciałem

var miejsce := {}     ## wynik Biegi.tu, pusty poza schodami
var biegi: Biegi
var siatka: Siatka
var idzie := 0.0      ## ile chodu w tym ruchu: 0 stoi, 1 idzie
var kr := 0.0         ## siła planu kroków

var _bylo := false
var _par := 0
var _obnizenie := 0.0
var _gdzie: Array = [null, null]
var _boki := [0.0, 0.0]
var _buty := []
var _kosci := []
var _miednica := 0
var _udo := 0.4
var _lydka := 0.4


## Wymiary buta w pozie spoczynkowej: kostka nad podeszwą i obrys podeszwy względem kostki.
func przygotuj(cialo: MeshInstance3D) -> void:
	var s := get_skeleton()
	_miednica = s.find_bone("Pelvis")
	for n in NOGI:
		_kosci.append(n.map(func(k): return s.find_bone(k)))
	var spocz := func(i: int) -> Vector3: return s.get_bone_global_rest(i).origin
	_udo = spocz.call(_kosci[0][0]).distance_to(spocz.call(_kosci[0][1]))
	_lydka = spocz.call(_kosci[0][1]).distance_to(spocz.call(_kosci[0][2]))
	var a := cialo.mesh.surface_get_arrays(0)
	var wierz: PackedVector3Array = a[Mesh.ARRAY_VERTEX]
	var kosci: PackedInt32Array = a[Mesh.ARRAY_BONES]
	var wagi: PackedFloat32Array = a[Mesh.ARRAY_WEIGHTS]
	var po := kosci.size() / wierz.size()
	var skora := cialo.skin
	var macierze := {}
	var czyje := {}
	for i in skora.get_bind_count():
		var b := skora.get_bind_bone(i)
		if b < 0:
			b = s.find_bone(skora.get_bind_name(i))
		for k in 2:
			if b == _kosci[k][2] or b == _kosci[k][3]:
				czyje[i] = k
				macierze[i] = s.get_bone_global_rest(b) * skora.get_bind_pose(i)
	for k in 2:
		_buty.append({spoczynek = s.get_bone_global_rest(_kosci[k][2]).basis.orthonormalized(), kostka = spocz.call(_kosci[k][2]), dno = INF, obrys = []})
		for j in 16:
			_buty[k].obrys.append([-INF, Vector3.ZERO])
	for i in wierz.size():
		var waga := [0.0, 0.0]
		var m: Variant = null
		for j in po:
			var q := kosci[i * po + j]
			if wagi[i * po + j] > 0.0 and czyje.has(q):
				waga[czyje[q]] += wagi[i * po + j]
				m = macierze[q]
		for k in 2:
			if waga[k] < 0.78:
				continue
			var bt: Dictionary = _buty[k]
			var v: Vector3 = m * wierz[i]
			if v.y > bt.kostka.y:
				continue
			bt.dno = minf(bt.dno, v.y)
			v -= bt.kostka
			for j in 16:
				var d := v.x * cos(j * PI / 8.0) + v.z * sin(j * PI / 8.0)
				if d > bt.obrys[j][0]:
					bt.obrys[j] = [d, Vector3(v.x, 0, v.z)]
	for k in 2:
		_buty[k].wys = _buty[k].kostka.y - _buty[k].dno


## O ile przesunąć fazę chodu, żeby ręce i tułów szły zgodnie ze stopami.
func poprawka_fazy(faza: float, kat: float) -> float:
	if miejsce.is_empty():
		return 0.0
	var c := Vector3(sin(kat), 0, cos(kat)).dot(miejsce.b.kier)
	if absf(c) < 0.35:
		return 0.0
	var cel := func(par: int) -> float: return FAZA_L + signf(c) * PI * (miejsce.u - par)
	# przy wejściu na schody zaczyna noga, której kolej wypada bliżej
	if kr < 0.05:
		_par = 0 if absf(wrapf(cel.call(0) - faza, -PI, PI)) < PI / 2.0 else 1
	return wrapf(cel.call(_par) - faza, -PI, PI)


func _process_modification_with_delta(dt: float) -> void:
	if miejsce.is_empty() or _buty.is_empty() or biegi == null:
		if _bylo:
			_bylo = false
			_gdzie = [null, null]
			_obnizenie = 0.0
			kr = 0.0
		return
	_bylo = true
	var s := get_skeleton()
	var doSwiata := s.global_transform
	var zeSwiata := doSwiata.affine_inverse()
	var cialo: Node3D = s.owner if s.owner is Postac else s.get_parent_node_3d()
	var srodek := cialo.global_position
	var ob := doSwiata.basis.orthonormalized()
	var b: Dictionary = miejsce.b
	var os: Vector3 = b.kier
	var poprz := Vector3(0, 0, 1) if b.os == "x" else Vector3(1, 0, 0)
	var c := (ob * Vector3.BACK).dot(os)  # 1 w górę, -1 w dół
	var plan: float = Biegi.gladko(0.25, 0.6, absf(c)) * miejsce.k * idzie
	var podl := srodek.y
	var cele := []
	for k in 2:
		var bt: Dictionary = _buty[k]
		var kostka: Vector3 = doSwiata * s.get_bone_global_pose(_kosci[k][2]).origin
		var obrys: Array = bt.obrys.map(func(e): return ob * e[1])
		var zasieg := -INF  # jak daleko but wystaje przed kostkę w stronę szczytu
		for e: Vector3 in obrys:
			zasieg = maxf(zasieg, e.dot(os))
		var spod := func(p: Vector3) -> float:
			var g := -1.0
			for e: Vector3 in obrys:
				g = maxf(g, biegi.pod(p + e, siatka, podl))
			return g
		# krok z planu
		var i := 2 * floori((miejsce.u - _par - k + 1) / 2.0) + _par + k
		var f: float = miejsce.u - i  # od -1 do 1, stopa stoi do ±0.6
		var sp: float
		var yp: float
		var wznos := 0.0
		var lot := false
		if absf(f) <= 0.6:
			sp = Biegi.miejsce_stopy(b, i)
			yp = Biegi.wysokosc_stopnia(b, i)
		else:
			var a := i if f > 0.0 else i - 2
			var g := (f - 0.6) / 0.8 if f > 0.0 else (f + 1.4) / 0.8
			wznos = sin(PI * g)
			sp = lerpf(Biegi.miejsce_stopy(b, a), Biegi.miejsce_stopy(b, a + 2), Biegi.gladko(0.26, 1.0, g))
			yp = lerpf(Biegi.wysokosc_stopnia(b, a), Biegi.wysokosc_stopnia(b, a + 2), Biegi.gladko(0.0, 0.6, g)) + 0.075 * wznos
			lot = true
		var biodro := srodek + ob * Vector3(bt.kostka.x * 1.05, 0, 0)
		var bok := biodro.dot(poprz)
		# w powietrzu stopa wraca na szerokość bioder, na stopniu nie ślizga się w bok
		if _gdzie[k] == null or kr < 0.05:
			_boki[k] = bok
		elif lot:
			_boki[k] = lerpf(_boki[k], bok, minf(1.0, dt * 14.0))
		else:
			_boki[k] = clampf(_boki[k], bok - 0.16, bok + 0.16)
		var krok: Vector3 = os * (sp - zasieg) + poprz * _boki[k]
		# stanie: but dosunięty do krawędzi najbliższego stopnia
		var stoi := kostka if idzie > 0.98 else biodro.lerp(kostka, idzie)
		stoi.y = 0.0
		var ss := stoi.dot(os)
		if ss + zasieg > b.od - 0.08 and ss + zasieg < b.od + b.krok * b.n and plan <= 0.98:
			var kraw: float = b.od + roundf((ss + zasieg - b.od) / b.krok) * b.krok - 0.01
			stoi += os * (lerpf(kraw - zasieg, ss, idzie) - ss)
		var ys: float = spod.call(stoi) + bt.wys + idzie * maxf(0.0, kostka.y - podl - bt.wys)
		var cel := stoi.lerp(krok, plan)
		cel.y = lerpf(ys, yp + bt.wys, plan) + (0.2 * plan * (1.0 - plan) if miejsce.k > 0.9 else 0.0)
		if plan > 0.02 and plan < 0.98:
			cel.y = maxf(cel.y, spod.call(cel) + bt.wys)
		# bez przeskoków przy zmianie kierunku i zatrzymaniu
		var g0: Vector3 = _gdzie[k] if _gdzie[k] != null else kostka
		var ruch := cel - g0
		var najw := 4.6 * dt
		var za_daleko := ruch.length() > najw and not Stan.szybko
		var g1 := g0 + (ruch.normalized() * najw if za_daleko else ruch)
		if za_daleko:
			var dno: float = spod.call(g1) + bt.wys
			if dno > g0.y + najw:
				g1 = g0 + Vector3(0, najw, 0)  # najpierw w górę, dopiero potem nad wyższy stopień
			else:
				g1.y = maxf(g1.y, dno)
		_gdzie[k] = g1
		cele.append([g1, wznos])
	kr = plan
	# ile obniżyć biodra, żeby obie nogi sięgały stopni
	var kk := Biegi.gladko(0.0, 0.6, miejsce.k)
	var nizej := 0.0
	for k in 2:
		var h: Vector3 = doSwiata * s.get_bone_global_pose(_kosci[k][0]).origin
		var q: Vector3 = cele[k][0]
		var r := (_udo + _lydka) * 0.985
		var d2 := Vector2(h.x - q.x, h.z - q.z).length_squared()
		nizej = maxf(nizej, h.y - q.y - sqrt(maxf(0.01, r * r - d2)))
	_obnizenie = lerpf(_obnizenie, nizej * kk, minf(1.0, dt * 14.0))
	var mi := s.get_bone_global_pose(_miednica)
	mi.origin.y -= _obnizenie
	s.set_bone_global_pose(_miednica, mi)
	for k in 2:
		_noga(s, k, zeSwiata * (cele[k][0] as Vector3), cele[k][1], kk, c)


## Zgina nogę tak, żeby kostka trafiła w cel. Liczy w układzie szkieletu.
func _noga(s: Skeleton3D, k: int, cel: Vector3, wznos: float, kk: float, c: float) -> void:
	var u := s.get_bone_global_pose(_kosci[k][0])
	var l := s.get_bone_global_pose(_kosci[k][1])
	var st := s.get_bone_global_pose(_kosci[k][2])
	var h := u.origin
	var g := st.origin.lerp(cel, kk)
	var d := clampf(h.distance_to(g), 0.15, (_udo + _lydka) * 0.998)
	var kier := (g - h).normalized()
	# kolano zgina się do przodu
	var przod := Vector3.BACK.lerp((l.origin - h).lerp(l.origin - st.origin, 0.5).normalized(), 0.25 * (1.0 - kk))
	przod = (przod - kier * przod.dot(kier)).normalized()
	var cs := clampf((_udo * _udo + d * d - _lydka * _lydka) / (2.0 * _udo * d), -1.0, 1.0)
	var kolano := h + kier * _udo * cs + przod * _udo * sqrt(1.0 - cs * cs)
	var kat_buta := st.basis.orthonormalized()
	u.basis = Basis(Quaternion((l.origin - h).normalized(), (kolano - h).normalized())) * u.basis
	s.set_bone_global_pose(_kosci[k][0], u)
	l = s.get_bone_global_pose(_kosci[k][1])
	st = s.get_bone_global_pose(_kosci[k][2])
	l.basis = Basis(Quaternion((st.origin - l.origin).normalized(), (h + kier * d - l.origin).normalized())) * l.basis
	s.set_bone_global_pose(_kosci[k][1], l)
	# podeszwa równolegle do stopnia, w powietrzu czubek lekko uniesiony albo opuszczony
	var plasko: float = kk * maxf(1.0 - idzie, Biegi.gladko(0.0, 0.7, miejsce.k))
	var poziomo := Basis(Vector3.RIGHT, 0.12 * wznos * (-1.0 if c > 0.0 else 1.0)) * (_buty[k].spoczynek as Basis)
	st = s.get_bone_global_pose(_kosci[k][2])
	var skala := st.basis.get_scale()
	st.basis = Basis(kat_buta.get_rotation_quaternion().slerp(poziomo.get_rotation_quaternion(), plasko)).scaled_local(skala)
	s.set_bone_global_pose(_kosci[k][2], st)
	var palce: int = _kosci[k][3]
	s.set_bone_pose_rotation(palce, s.get_bone_pose_rotation(palce).slerp(s.get_bone_rest(palce).basis.get_rotation_quaternion(), plasko))
