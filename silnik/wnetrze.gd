class_name Wnetrze
extends Node3D
## Jedno miejsce akcji: wyrenderowane tło, bryła do głębi, cieni i kolizji, prawdziwe światła oraz punkty do obejrzenia.

@export var srodek := Vector3.ZERO    ## punkt, na który patrzy kadr tła
@export var rozmiar := Vector2(10, 7) ## wymiary kadru tła w metrach
@export var siatka: Siatka
@export var deszcz := false
@export var biegi: Array[Dictionary] = []  ## schody, opis pól w silnik/biegi.gd

var jasnosc := 1.0
var schody: Biegi
var _mat: ShaderMaterial
var _mat_tla: ShaderMaterial
var _poswiaty: Array[Node] = []
var _czas := 0.0
var proste := false          ## renderer Compatibility, czyli gra w przeglądarce
var _mrugniecie := 0.0

@onready var bryla: MeshInstance3D = $Bryla
@onready var swiatla: Node3D = $Swiatla
@onready var punkty: Node3D = $Punkty
@onready var wejscia: Node3D = $Wejscia
@onready var osoby: Node3D = $Osoby


func _ready() -> void:
	schody = Biegi.new(biegi)
	_mat = bryla.material_override
	_mat_tla = $Tlo.material_override
	_poswiaty = $Poswiaty.get_children()
	# Shader tła musi znać te same światła, żeby cień postaci wyszedł dokładnie z ich proporcji.
	var gdzie := PackedVector4Array()
	var barwy := PackedVector3Array()
	proste = RenderingServer.get_current_rendering_method() == "gl_compatibility"
	for l: OmniLight3D in swiatla.get_children():
		if gdzie.size() == 8:
			push_warning("Najwyżej 8 świateł na wnętrze")
			break
		var p := l.global_position
		var c := l.light_color.srgb_to_linear() * l.light_energy
		gdzie.append(Vector4(p.x, p.y, p.z, l.omni_range))
		barwy.append(Vector3(c.r, c.g, c.b))
		if proste:
			l.shadow_enabled = false
			l.light_cull_mask &= ~1
	_mat.set_shader_parameter("ile", gdzie.size())
	_mat.set_shader_parameter("lampy", gdzie)
	_mat.set_shader_parameter("barwy", barwy)
	_mat.set_shader_parameter("proste", proste)
	_mat.set_shader_parameter("sila_latarki", 0.12 if proste else 1.0)
	Obraz.wnetrze_gotowe(self)


## Cienie postaci w przeglądarce: kapsuły rozpięte na kościach trafiają do shadera tła.
func cienie(postacie: Array) -> void:
	if not proste:
		return
	var a := PackedVector4Array()
	var b := PackedVector4Array()
	for p: Postac in postacie:
		if a.size() + 4 > 16:
			break
		for k in p.kapsuly():
			a.append(Vector4(k[0].x, k[0].y, k[0].z, k[2]))
			b.append(Vector4(k[1].x, k[1].y, k[1].z, 0.0))
	_mat.set_shader_parameter("ile_kapsul", a.size())
	a.resize(16)
	b.resize(16)
	_mat.set_shader_parameter("kapsuly_a", a)
	_mat.set_shader_parameter("kapsuly_b", b)


func wejscie(skad: String) -> Marker3D:
	return wejscia.get_node_or_null(skad) if wejscia.has_node(skad) else wejscia.get_node("poczatek")


## Suma światła w punkcie, potrzebna do ekspozycji postaci.
func swiatlo_w(p: Vector3) -> float:
	var s := Color.BLACK
	for l: OmniLight3D in swiatla.get_children():
		var d := maxf(0.4, l.global_position.distance_to(p))
		var n := maxf(1.0 - pow(d / l.omni_range, 4.0), 0.0)
		s += l.light_color.srgb_to_linear() * (l.light_energy * n * n / (d * d))
	return maxf(s.r, maxf(s.g, s.b))


func tik(dt: float, ciemno: bool) -> void:
	_czas += dt
	if randf() < dt * 0.12:
		_mrugniecie = 0.35
	_mrugniecie = maxf(0.0, _mrugniecie - dt)
	var cel := (0.16 if ciemno else 1.0) * (1.0 - 0.02 * sin(_czas * 13.0) * sin(_czas * 3.1)
			- (0.12 if _mrugniecie > 0.0 and randf() < 0.5 else 0.0))
	jasnosc = lerpf(jasnosc, cel, minf(1.0, dt * (20.0 if ciemno else 12.0)))
	_mat.set_shader_parameter("jasnosc", jasnosc)
	_mat_tla.set_shader_parameter("jasnosc", jasnosc)
	for i in _poswiaty.size():
		_poswiaty[i].set_instance_shader_parameter("sila",
				jasnosc * (0.045 + 0.02 * sin(_czas * 0.7 + i * 1.7) + 0.012 * sin(_czas * 2.3 + i * 5.1)))
