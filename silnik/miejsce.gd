class_name Miejsce
extends Scena
## Wzór miejsca akcji. Prawdziwe miejsca są w fabula/miejsca/<nazwa>.gd, a ich wygląd w scenografia/<nazwa>/.
## Kliknięcie kropki woła funkcję punkt_<nazwa węzła z Punkty>, wejście do miejsca woła wejscie().

var nazwa := ""


## Czy miejsce jest już na mapie.
func otwarte() -> bool:
	return true

## Podpowiedź pod nazwą na mapie.
func wskazowka() -> String:
	return ""

## Czy kropka ma się w ogóle pokazać.
func dostepny(_punkt: String) -> bool:
	return true

## Kto tu jest: [{id, podpis, rozmowa}, ...]. Gdzie stoi, mówi znacznik Osoby/<id> w scenie miejsca.
func ludzie() -> Array:
	return []

func wejscie() -> void:
	pass
