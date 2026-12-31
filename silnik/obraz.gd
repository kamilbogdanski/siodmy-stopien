extends Node
## Obraz i płynność: HDR, rozdzielczość, poziomy jakości i licznik klatek.
## Gra pilnuje, żeby nie zejść poniżej 30 klatek na sekundę. Kiedy komputer nie nadąża, najpierw upraszcza cienie,
## a potem liczy obraz 3D w mniejszej rozdzielczości i go wyostrza. Napisy zawsze zostają w pełnej rozdzielczości.

signal zmiana

const USTAWIENIA := "user://ustawienia.cfg"
const NAZWY: Array[String] = ["najniższa", "niska", "średnia", "wysoka", "najwyższa"]
## cienie: ile lamp rzuca cień, miekkie: cień rozmywa się z odległością, filtr i atlas: jakość cieni,
## msaa: wygładzanie krawędzi, skala: część pełnej rozdzielczości obrazu 3D
const POZIOMY: Array[Dictionary] = [
	{cienie = 2, miekkie = false, filtr = 1, atlas = 2048, msaa = 0, skala = 0.60},
	{cienie = 3, miekkie = false, filtr = 1, atlas = 2048, msaa = 1, skala = 0.72},
	{cienie = 4, miekkie = false, filtr = 2, atlas = 4096, msaa = 1, skala = 0.86},
	{cienie = 5, miekkie = true, filtr = 2, atlas = 4096, msaa = 1, skala = 1.0},
	{cienie = 8, miekkie = true, filtr = 3, atlas = 4096, msaa = 2, skala = 1.0},
]
const CEL_KLATEK := 40.0  ## z zapasem nad 30, żeby zadyszka nie schodziła poniżej

var poziom := 3
var automat := true        ## sam dobiera poziom
var chce_hdr := true
var licznik := false
var pilnuj := true         ## test płynności wyłącza na chwilę dobieranie

var _wnetrze: Wnetrze
var _proste := false
var _napis: Label
var _czas := 0.0
var _klatki := 0
var _wolne := 0
var _hdr := false


func _ready() -> void:
	process_mode = Node.PROCESS_MODE_ALWAYS
	get_window().title = "Siódmy stopień"  # nazwa projektu jest bez polskich liter, bo tak nazywa się program na Macu
	_proste = RenderingServer.get_current_rendering_method() == "gl_compatibility"
	var c := ConfigFile.new()
	c.load(USTAWIENIA)
	poziom = clampi(c.get_value("obraz", "poziom", 3), 0, 4)
	automat = c.get_value("obraz", "automat", true)
	chce_hdr = c.get_value("obraz", "hdr", true)
	licznik = c.get_value("obraz", "licznik", false)
	if not OS.has_feature("editor") and not OS.has_feature("web") and DisplayServer.get_name() != "headless" \
			and not OS.get_cmdline_args().has("--windowed") and c.get_value("obraz", "pelny_ekran", true):
		DisplayServer.window_set_mode(DisplayServer.WINDOW_MODE_FULLSCREEN)
	var w := CanvasLayer.new()
	w.layer = 120
	add_child(w)
	_napis = Label.new()
	_napis.position = Vector2(12, 8)
	_napis.add_theme_font_size_override("font_size", 14)
	_napis.add_theme_color_override("font_outline_color", Color.BLACK)
	_napis.add_theme_constant_override("outline_size", 5)
	w.add_child(_napis)
	_sprawdz_hdr()
	zastosuj()


func zapisz() -> void:
	var c := ConfigFile.new()
	c.load(USTAWIENIA)
	for k in ["poziom", "automat", "licznik"]:
		c.set_value("obraz", k, get(k))
	c.set_value("obraz", "hdr", chce_hdr)
	c.save(USTAWIENIA)


func pelny_ekran() -> void:
	var p := DisplayServer.window_get_mode() == DisplayServer.WINDOW_MODE_FULLSCREEN
	DisplayServer.window_set_mode(DisplayServer.WINDOW_MODE_WINDOWED if p else DisplayServer.WINDOW_MODE_FULLSCREEN)
	var c := ConfigFile.new()
	c.load(USTAWIENIA)
	c.set_value("obraz", "pelny_ekran", not p)
	c.save(USTAWIENIA)


# ── jakość ───────────────────────────────────────────────────────────────

func ustaw_poziom(p: int, sam := false) -> void:
	automat = sam
	poziom = clampi(p, 0, POZIOMY.size() - 1)
	zastosuj()
	zapisz()


func opis_poziomu() -> String:
	return ("automatyczna, teraz %s" if automat else "%s") % NAZWY[poziom]


## Nowe wnętrze zgłasza się tutaj, żeby jego lampy dostały cienie na miarę komputera.
func wnetrze_gotowe(w: Wnetrze) -> void:
	_wnetrze = w
	_lampy()
	_wolne = 0


func zastosuj() -> void:
	if _proste:
		return
	var d := POZIOMY[poziom]
	var w := get_window()
	w.msaa_3d = [Viewport.MSAA_DISABLED, Viewport.MSAA_2X, Viewport.MSAA_4X][d.msaa]
	w.screen_space_aa = Viewport.SCREEN_SPACE_AA_FXAA if d.msaa == 0 else Viewport.SCREEN_SPACE_AA_DISABLED
	w.scaling_3d_mode = Viewport.SCALING_3D_MODE_BILINEAR if d.skala == 1.0 \
			else Viewport.SCALING_3D_MODE_METALFX_SPATIAL if OS.has_feature("macos") and RenderingServer.get_current_rendering_driver_name() == "metal" \
			else Viewport.SCALING_3D_MODE_FSR
	w.scaling_3d_scale = d.skala
	w.positional_shadow_atlas_size = d.atlas
	RenderingServer.positional_soft_shadow_filter_set_quality(d.filtr)
	_lampy()
	zmiana.emit()


func _lampy() -> void:
	if not is_instance_valid(_wnetrze) or _proste:
		return
	var d := POZIOMY[poziom]
	var l := _wnetrze.swiatla.get_children()
	l.sort_custom(func(a, b): return a.light_energy > b.light_energy)
	for i in l.size():
		l[i].shadow_enabled = i < d.cienie
		l[i].light_size = 0.22 if d.miekkie else 0.0
		l[i].shadow_blur = 1.4 if d.miekkie else 2.2


# ── HDR ──────────────────────────────────────────────────────────────────

func hdr_mozliwe() -> bool:
	return DisplayServer.has_feature(DisplayServer.FEATURE_HDR_OUTPUT) and DisplayServer.window_is_hdr_output_supported()


func opis_hdr() -> String:
	if not chce_hdr:
		return "wyłączony"
	if not hdr_mozliwe():
		return "ten ekran go nie ma"
	return "włączony, %.1f × biel" % get_window().get_output_max_linear_value()


func przelacz_hdr() -> void:
	chce_hdr = not chce_hdr
	zapisz()
	_sprawdz_hdr()
	zmiana.emit()


## Okno mogło trafić na inny ekran, więc sprawdzamy to co chwilę.
func _sprawdz_hdr() -> void:
	var w := get_window()
	var tak := chce_hdr and hdr_mozliwe()
	var na_probe := OS.get_cmdline_user_args().has("--hdr2d")  # test bez ekranu HDR: ta sama ścieżka, udawany zapas
	if tak != _hdr:
		_hdr = tak
		w.hdr_output_requested = tak
	w.use_hdr_2d = tak or na_probe
	RenderingServer.global_shader_parameter_set("liniowo", tak or na_probe)
	RenderingServer.global_shader_parameter_set("zapas", clampf(w.get_output_max_linear_value(), 1.0, 8.0) if tak else 1.0)


# ── licznik i pilnowanie płynności ───────────────────────────────────────

func _process(dt: float) -> void:
	_czas += dt
	_klatki += 1
	if _czas < 0.5:
		return
	var fps := _klatki / _czas
	_czas = 0.0
	_klatki = 0
	_sprawdz_hdr()
	_napis.visible = licznik
	if licznik:
		var r := get_window().size
		_napis.text = "%d kl./s, %d × %d, jakość %s%s" % [roundi(fps), r.x, r.y, NAZWY[poziom], ", HDR" if _hdr else ""]
	if not automat or not pilnuj or _proste or _wnetrze == null or not get_window().has_focus():
		_wolne = 0
		return
	_wolne = _wolne + 1 if fps < CEL_KLATEK else maxi(0, _wolne - 1)
	if _wolne >= 4 and poziom > 0:  # około dwóch sekund poniżej celu
		_wolne = -4
		ustaw_poziom(poziom - 1, true)
