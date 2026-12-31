class_name Fabula
extends Node
## Łączy silnik z opowieścią. Sama opowieść leży w folderach fabula/, postacie/ i zakonczenia/.

## Kolejność na mapie.
const MIEJSCA: Array[String] = ["biuro", "ulica", "bar", "schody", "m14", "lab", "komisariat", "sadowa", "willa", "cmentarz"]
const ROZMOWCY: Array[String] = ["bruno", "nadia", "marek", "lena", "halski", "wera", "kania"]
## O tych miejscach cel w dzienniku nie mówi, więc zapowiada je komunikat.
const ZAPOWIADANE: Array[String] = ["komisariat", "sadowa", "willa", "cmentarz"]

var g: Gra
var ui: Interfejs
var miejsca := {}
var rozmowy := {}
var dziennik: Dziennik
var wnioski: Wnioski
var final: Final


func przygotuj(gra: Gra, interfejs: Interfejs) -> void:
	g = gra
	ui = interfejs
	for m in MIEJSCA:
		miejsca[m] = _nowa(load("res://fabula/miejsca/%s.gd" % m).new())
	for r in ROZMOWCY:
		rozmowy[r] = _nowa(load("res://fabula/rozmowy/%s.gd" % r).new())
	dziennik = _nowa(Dziennik.new())
	wnioski = _nowa(Wnioski.new())
	final = _nowa(Final.new())


func _nowa(s: Scena) -> Scena:
	s.fabula = self
	s.g = g
	s.ui = ui
	return s


func nazwa(id: String) -> String:
	return miejsca[id].nazwa if miejsca.has(id) else ""


func daj(k: String) -> void:
	var nowy := not Stan.mam(k)
	if nowy:
		Stan.dowody.append(k)
		Dzwiek.graj("znalezione")
	await ui.pokaz_dowod(k)
	if nowy:
		ui.nowy_dowod(k)
		Stan.zapisz()


## Po zamknięciu tablicy odgrywa scenę należącą do nowego wniosku, jeśli taka jest.
func dokoncz_wniosek() -> void:
	var w := Stan.do_odegrania
	Stan.do_odegrania = ""
	if w != "" and wnioski.has_method("wniosek_" + w):
		await g.scena(Callable(wnioski, "wniosek_" + w))
	else:
		g.odswiez()


## Miejsca, które właśnie pojawiły się na mapie. Każde zgłasza tylko raz.
func nowe_miejsca() -> Array:
	var l := ZAPOWIADANE.filter(func(m): return not Stan.fakt("mapa_" + m) and miejsca[m].otwarte())
	for m in l:
		Stan.fakty["mapa_" + m] = true
	return l
