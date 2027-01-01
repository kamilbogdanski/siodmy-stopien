extends Miejsce

func _init() -> void:
	nazwa = "Sadowa 12, mieszkanie 3"

func otwarte() -> bool:
	return mam("klucze")

func wskazowka() -> String:
	return "Pali się światło" if _jest_lena() else "Klucz pasuje" if not mam(["bilety", "notes"]) else ""

## Lena siedzi tu po pierwszej rozmowie w biurze, dopóki z nią nie pogadasz.
func _jest_lena() -> bool:
	return fakt("lena0") and not fakt("lenaS")

func ludzie() -> Array:
	return [{id = "lena", podpis = "Lena", rozmowa = fabula.rozmowy.lena.na_sadowej}] if _jest_lena() else []

func wejscie() -> void:
	if raz("sad"):
		await rozmowa("sadowa.intro")

func punkt_mia() -> void:
	await rozmowa("sadowa.kreski")

func punkt_wal() -> void:
	if not mam("bilety"):
		await rozmowa("sadowa.walizka")
	await daj("bilety")
	await rozmowa("sadowa.walizka_po")

func punkt_lus() -> void:
	var c: String = await wybierz([["Zdejmij prześcieradło", "z"], ["Nie ruszaj", "n"]], "-",
			"Lustro jest zasłonięte prześcieradłem. Tak się robi, kiedy ktoś w domu umrze.")
	await rozmowa("sadowa.lustro_nie" if c == "n" else "sadowa.lustro_ja" if wiem("ja") else "sadowa.lustro")

func punkt_sto() -> void:
	await rozmowa("sadowa.kubki")

func punkt_biu() -> void:
	await rozmowa("sadowa.maszyna")

func punkt_not() -> void:
	if not mam("notes"):
		await rozmowa("sadowa.notes")
	await daj("notes")
	await rozmowa("sadowa.notes_po")

func punkt_row() -> void:
	await rozmowa("sadowa.rower")

func punkt_loz() -> void:
	await rozmowa("sadowa.lozko")

func punkt_rys() -> void:
	await ui.pokaz_widok("rysunki", "Rysunki Leny")
	await rozmowa("sadowa.rysunki")

func punkt_okn() -> void:
	await ui.pokaz_widok("okno_sadowa", "Widok z okna")
	await rozmowa("sadowa.okno")
