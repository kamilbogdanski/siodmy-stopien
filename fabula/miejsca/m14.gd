extends Miejsce

func _init() -> void:
	nazwa = "Lokal 14"

func otwarte() -> bool:
	return fakt("nadia0")

func wskazowka() -> String:
	return "Porozmawiaj jeszcze raz z Nadią" if wiem("cena") and not fakt("wyzn") else ""

func ludzie() -> Array:
	return [{id = "nadia", podpis = "Nadia", rozmowa = fabula.rozmowy.nadia.rozmawiaj},
			{id = "marek", wpatrzony = false, podpis = "Marek", rozmowa = fabula.rozmowy.marek.rozmawiaj}]

func wejscie() -> void:
	if raz("nadia0"):
		await rozmowa("m14.intro")

func punkt_kap() -> void:
	await daj("kapelusz")
	if raz("kap"):
		await rozmowa("m14.kapelusz")

func punkt_fot() -> void:
	await ui.pokaz_widok("zdj_nadia", "Zdjęcia na ścianie")
	await rozmowa("m14.zdjecia")

func punkt_mag() -> void:
	if mam("tasma"):
		ustal("tape")
		await rozmowa("m14.nagranie")
	else:
		await rozmowa("m14.magnetofon")

func punkt_kre() -> void:
	if not fakt("nadiaPek"):
		await rozmowa("m14.kredens_nie")
		ustal("widziane_m14_kre", false)
		return
	await daj("umowa")
	await rozmowa("m14.kredens")

func punkt_okn() -> void:
	await ui.pokaz_widok("okno_nadia", "Widok z okna")
	await rozmowa("m14.okno")
