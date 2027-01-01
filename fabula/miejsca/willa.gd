extends Miejsce

func _init() -> void:
	nazwa = "Willa Halskich"

func otwarte() -> bool:
	return fakt("wera1")

func wskazowka() -> String:
	return "Dziś nikogo nie ma w domu" if not mam(["czek", "prawa"]) else ""

func wejscie() -> void:
	if raz("wil"):
		await rozmowa("willa.intro")

func punkt_por() -> void:
	await ui.pokaz_widok("portret", "Portret Wery")
	await rozmowa("willa.portret")
	ustal("popiol")

func punkt_slu() -> void:
	ustal("slub")
	await ui.pokaz_widok("zdj_slubne", "Zdjęcie ślubne")
	await rozmowa("willa.slub")

func punkt_sej() -> void:
	if mam("czek"):
		await rozmowa("willa.sejf_pusty")
		return
	await ui.pokaz_widok("sejf", "Krzywo wiszący obraz")
	await rozmowa("willa.sejf")
	while true:
		var c: String = await wybierz([["1701", "a"], ["1801", "b"], ["1206", "c"], ["Zostaw sejf", "x"]], "-", "To pewnie jakaś data. Tylko która?")
		if c == "x":
			return
		if c == "c":
			break
		Dzwiek.graj("pudlo", 4.0)
		await rozmowa("willa.sejf_" + c)
	Dzwiek.graj("wniosek")
	await rozmowa("willa.sejf_c")
	await daj("czek")
	await rozmowa("willa.czek")

func punkt_toa() -> void:
	if not mam("prawa"):
		await rozmowa("willa.toaletka")
	await daj("prawa")
	await rozmowa("willa.prawa_para" if mam("rekawiczka") else "willa.prawa")

func punkt_for() -> void:
	if await wybierz([["Zagraj", "z"], ["Zostaw", "o"]], "-", "Fortepian był otwarty, na pulpicie leżały nuty.") == "o":
		return
	Dzwiek.graj("fortepian")
	await rozmowa("willa.fortepian")

func punkt_tel() -> void:
	if not raz("wilTel"):
		await rozmowa("willa.telefon_juz")
		return
	Dzwiek.graj("telefon")
	if await wybierz([["Odbierz i milcz", "m"], ["Pozwól mu dzwonić", "n"]], "-", "Telefon zadzwonił akurat, kiedy koło niego przechodziłem.") == "n":
		await rozmowa("willa.telefon_nie")
		return
	await rozmowa("willa.telefon")

func punkt_sto() -> void:
	await rozmowa("willa.kieliszki")

func punkt_okn() -> void:
	await ui.pokaz_widok("okno_willa", "Widok z tarasu")
	await rozmowa("willa.taras")
