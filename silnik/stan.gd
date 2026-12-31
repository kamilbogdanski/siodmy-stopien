extends Node
## Stan śledztwa: co gracz znalazł, co ustalił, gdzie jest. Zapisuje się sam po każdej scenie.

const PLIK := "user://zapis.json"
const PLIK_ZAKONCZEN := "user://zakonczenia.json"

var pokoj := "biuro"
var dowody: Array[String] = []
var wnioski: Array[String] = []
var fakty := {}          ## drobne znaczniki fabuły, na przykład fakty.kod = true
var do_odegrania := ""   ## wniosek, po którym trzeba jeszcze pokazać scenę
var szybko := false      ## przyspiesza wszystko w testach
var bez_zapisu := false  ## testy nie ruszają prawdziwego zapisu


func nowa_gra() -> void:
	pokoj = "biuro"
	dowody.clear()
	wnioski.clear()
	fakty.clear()
	do_odegrania = ""


## Czy gracz ma wszystkie podane dowody.
func mam(klucze: Variant) -> bool:
	if klucze is String:
		return dowody.has(klucze)
	return klucze.all(func(k): return dowody.has(k))


## Czy detektyw doszedł już do danego wniosku.
func wiem(klucz: String) -> bool:
	return wnioski.has(klucz)


func fakt(klucz: String) -> bool:
	return bool(fakty.get(klucz, false))


## Wszystkie dowody i wnioski podstawowe. Dodatkowe nie są potrzebne do żadnego zakończenia.
func komplet() -> bool:
	return Dowody.LISTA.keys().all(func(k): return Dowody.DODATKOWE.has(k) or mam(k)) \
			and Wnioski.LISTA.all(func(w): return w.dodatkowy or wiem(w.id))


func jest_zapis() -> bool:
	return FileAccess.file_exists(PLIK)


func zapisz() -> void:
	if bez_zapisu:
		return
	var p := FileAccess.open(PLIK, FileAccess.WRITE)
	if p:
		p.store_string(JSON.stringify({pokoj = pokoj, dowody = dowody, wnioski = wnioski, fakty = fakty}))


func wczytaj() -> bool:
	var d: Variant = _json(PLIK)
	if not d is Dictionary:
		return false
	nowa_gra()
	pokoj = str(d.get("pokoj", "biuro"))
	dowody.assign(d.get("dowody", []))
	wnioski.assign(d.get("wnioski", []))
	fakty = d.get("fakty", {})
	return true


## Nazwa miejsca z zapisu, do przycisku „Kontynuuj”.
func pokoj_z_zapisu() -> String:
	var d: Variant = _json(PLIK)
	return str(d.get("pokoj", "")) if d is Dictionary else ""


func skasuj_zapis() -> void:
	if not bez_zapisu and FileAccess.file_exists(PLIK):
		DirAccess.remove_absolute(ProjectSettings.globalize_path(PLIK))


func zakonczenia() -> Array:
	var d: Variant = _json(PLIK_ZAKONCZEN)
	return d if d is Array else []


func dodaj_zakonczenie(klucz: String) -> void:
	var z := zakonczenia()
	if bez_zapisu or z.has(klucz):
		return
	z.append(klucz)
	var p := FileAccess.open(PLIK_ZAKONCZEN, FileAccess.WRITE)
	if p:
		p.store_string(JSON.stringify(z))


func _json(sciezka: String) -> Variant:
	if not FileAccess.file_exists(sciezka):
		return null
	return JSON.parse_string(FileAccess.get_file_as_string(sciezka))


## Czeka podaną liczbę sekund (w testach prawie nic).
func czekaj(sekundy: float) -> void:
	await get_tree().create_timer(sekundy * (0.02 if szybko else 1.0)).timeout
