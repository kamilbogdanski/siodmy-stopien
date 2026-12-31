class_name Scena
extends RefCounted
## Skróty, dzięki którym fabuła czyta się jak scenariusz. Dziedziczą po niej miejsca, rozmowy, wnioski i finał.

var fabula: Fabula
var g: Gra
var ui: Interfejs


## Odgrywa fragment z pliku .txt. Klucz to nazwa pliku i nazwa fragmentu, na przykład „bruno.pierwszy”.
func rozmowa(klucz: String, wstawki := {}) -> void:
	await ui.rozmowa(klucz, wstawki)

## Pokazuje odpowiedzi [[tekst, wartość], ...] i zwraca wartość wybranej.
func wybierz(lista: Array, kto := "-", pytanie := "") -> Variant:
	return await ui.wybierz(lista, kto, pytanie)

func mam(k: Variant) -> bool:
	return Stan.mam(k)

func wiem(k: String) -> bool:
	return Stan.wiem(k)

func fakt(k: String) -> bool:
	return Stan.fakt(k)

func ustal(k: String, w: Variant = true) -> void:
	Stan.fakty[k] = w

## Prawda tylko za pierwszym razem.
func raz(k: String) -> bool:
	if fakt(k):
		return false
	ustal(k)
	return true

## Pokazuje dowód z bliska, a jeśli jest nowy, dopisuje go do akt.
func daj(k: String) -> void:
	await fabula.daj(k)

## Zeznanie obalone dowodem: zapisuje znacznik i odgrywa rozmowę.
func cios(klucz: String, znaki: Array) -> void:
	for z in znaki:
		ustal(z)
	await rozmowa(klucz)

func ile(znaki: Array) -> int:
	return znaki.filter(fakt).size()
