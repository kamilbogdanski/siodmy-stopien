extends Node
## Lektor: nagrane głosy postaci dla osób, które wolą słuchać, niż czytać. Włącza się w menu, przyciskiem „Głos” albo klawiszem G.
## Nagrania leżą w res://dzwiek/glosy/<skrót>.mp3. Skrót liczy się z głosu i tekstu (funkcja skrot), więc po zmianie
## tekstu gra szuka nowego pliku. Kiedy go nie ma, próbuje przeczytać tekst głosem systemowym.

const USTAWIENIA := "user://ustawienia.cfg"
## litera mówiącego -> głos, I to głos, który czyta przyciski, dowody i wnioski
const GLOS := {"T": "t", "-": "t", "G": "g", "K": "k", "H": "h", "B": "b", "M": "m", "N": "n", "L": "l", "W": "w", "P": "p", "I": "i"}

var wlaczony := false
var brakuje: Array[String] = []   ## kwestie bez nagrania, przydatne po zmianach w tekstach
var _g := AudioStreamPlayer.new()
var _kolejka: Array = []
var _podpowiedz := false
var _strona: JavaScriptObject    ## w przeglądarce nagrania leżą obok strony i odtwarza je ona sama
var _strona_gra := false


func _ready() -> void:
	process_mode = Node.PROCESS_MODE_ALWAYS
	_g.bus = Dzwiek.szyna_lektora()
	add_child(_g)
	_g.finished.connect(_nastepna)
	if OS.has_feature("web"):
		_strona = JavaScriptBridge.get_interface("Glosy")
	var c := ConfigFile.new()
	if c.load(USTAWIENIA) == OK:
		wlaczony = c.get_value("lektor", "wlaczony", false)


func _process(_dt: float) -> void:
	Dzwiek.pod_glosem(_g.playing or _strona_gra)
	if _strona_gra and not _strona.gra():
		_strona_gra = false
		_nastepna()


func przelacz() -> void:
	wlaczony = not wlaczony
	var c := ConfigFile.new()
	c.load(USTAWIENIA)
	c.set_value("lektor", "wlaczony", wlaczony)
	c.save(USTAWIENIA)
	if wlaczony:
		mow("I", "Czytanie dialogów włączone.")
	else:
		ucisz()


## Przerywa to, co mówi teraz, i czyta nową kwestię.
func mow(kto: String, tekst: String) -> void:
	if wlaczony:
		ucisz()
		dopowiedz(kto, tekst)


## Dokłada kwestię na koniec kolejki.
func dopowiedz(kto: String, tekst: String) -> void:
	if not wlaczony or tekst == "":
		return
	if not ResourceLoader.exists("res://dzwiek/glosy/%s.mp3" % skrot(kto, tekst)):
		brakuje.append("%s: %s" % [kto, tekst])
	var wolny := not mowi()
	_kolejka.append([kto, tekst])
	if wolny:
		_nastepna()


## Nazwa przycisku pod kursorem. Nie przerywa kwestii postaci.
func podpowiedz(tekst: String) -> void:
	if wlaczony and (not mowi() or _podpowiedz):
		mow("I", tekst)
		_podpowiedz = true


func mowi() -> bool:
	return _g.playing or _strona_gra or not _kolejka.is_empty()


## Ile sekund trwa już bieżące nagranie, albo -1, gdy nic nie gra. Dla ust na portrecie.
func sekunda() -> float:
	return _g.get_playback_position() + AudioServer.get_time_since_last_mix() if _g.playing else -1.0


func ucisz() -> void:
	_kolejka.clear()
	_podpowiedz = false
	_g.stop()
	if _strona_gra:
		_strona_gra = false
		_strona.cicho()
	if DisplayServer.has_feature(DisplayServer.FEATURE_TEXT_TO_SPEECH) and DisplayServer.tts_is_speaking():
		DisplayServer.tts_stop()


func _nastepna() -> void:
	if _kolejka.is_empty():
		_podpowiedz = false
		return
	var q: Array = _kolejka.pop_front()
	var nazwa := skrot(q[0], q[1])
	if _strona:
		_strona_gra = _strona.graj(nazwa)
		if _strona_gra:
			return
	var plik := "res://dzwiek/glosy/%s.mp3" % nazwa
	if ResourceLoader.exists(plik):
		_g.stream = load(plik)
		_g.play()
		return
	if DisplayServer.has_feature(DisplayServer.FEATURE_TEXT_TO_SPEECH):
		var l := DisplayServer.tts_get_voices_for_language("pl")
		if not l.is_empty():
			DisplayServer.tts_speak(q[1], l[0])


static func skrot(kto: String, tekst: String) -> String:
	var a := 0x811c9dc5
	var b := 0x1b873593
	for z in GLOS[kto] + "|" + " ".join(tekst.split(" ", false)).strip_edges():
		var k: int = z.unicode_at(0)
		a = ((a ^ k) * 16777619) & 0xffffffff
		b = ((b ^ k) * 2246822519) & 0xffffffff
		b = (b ^ (b >> 13)) & 0xffffffff
	return String.num_int64(a, 36) + String.num_int64(b, 36).left(3)


func _unhandled_key_input(e: InputEvent) -> void:
	if e.pressed and not e.echo and e.keycode == KEY_G:
		przelacz()
