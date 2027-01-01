extends Miejsce

func _init() -> void:
	nazwa = "Komisariat, nocna zmiana"

func otwarte() -> bool:
	return mam("bezpiecznik")

func wskazowka() -> String:
	return "Ktoś wpisał do akt awarię" if not mam("dyzur") else "Depozyt jest otwarty" if fakt("kania") and not mam("klucze") else ""

func ludzie() -> Array:
	return [] if fabula.rozmowy.kania.jest_na_cmentarzu() else [{id = "kania", podpis = "Sierżant Kania", rozmowa = fabula.rozmowy.kania.rozmawiaj}]

func wejscie() -> void:
	if raz("kom"):
		await rozmowa("komisariat.intro")

func punkt_dyz() -> void:
	if not mam("dyzur"):
		await rozmowa("komisariat.dyzur")
	await daj("dyzur")
	await rozmowa("komisariat.dyzur_po")

func punkt_dep() -> void:
	if not fakt("kania"):
		await rozmowa("komisariat.depozyt_nie")
		return
	if not mam("klucze"):
		await rozmowa("komisariat.depozyt")
	await daj("klucze")
	await rozmowa("komisariat.depozyt_po")

func punkt_tel() -> void:
	await rozmowa("komisariat.telefon_wie" if mam("dyzur") else "komisariat.telefon")

func punkt_lis() -> void:
	await rozmowa("komisariat.listy")

func punkt_zeg() -> void:
	await rozmowa("komisariat.zegar")

func punkt_zdj() -> void:
	await ui.pokaz_widok("zdj_uscisk", "Zdjęcie w ramce")
	await rozmowa("komisariat.zdjecie")

func punkt_cel() -> void:
	if await wybierz([["Zajrzyj do środka", "d"], ["Odejdź", "o"]], "-", "Cela jest pusta, a drzwi są otwarte. Dziś nikogo nie zamknęli.") == "d":
		await rozmowa("komisariat.cela")

func punkt_law() -> void:
	await rozmowa("komisariat.lawka")
