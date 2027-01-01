extends Miejsce

func _init() -> void:
	nazwa = "Bar „Pod Zerem”"

func otwarte() -> bool:
	return wiem("prad")

func wskazowka() -> String:
	return "Bruno coś dla ciebie ma" if wiem("ja") and not mam("tasma") else "Wera siedzi w rogu" if mam("kroki") and not fakt("wera1") else ""

func ludzie() -> Array:
	return [{id = "bruno", podpis = "Bruno", rozmowa = fabula.rozmowy.bruno.rozmawiaj},
			{id = "wera", podpis = "Wera", poza = "siedzi", wpatrzony = false, rozmowa = fabula.rozmowy.wera.rozmawiaj} if mam("kroki")
			else {id = "lena", podpis = "Dziewczyna w rogu", poza = "siedzi", wpatrzony = false, rozmowa = fabula.rozmowy.lena.w_barze}]

func punkt_sza() -> void:
	await rozmowa("bar.szafa")

func punkt_men() -> void:
	await rozmowa("bar.kreda")

func punkt_pla1() -> void:
	await ui.pokaz_widok("plakat", "Plakat turnieju")
	await rozmowa("bar.plakat")

func punkt_sto() -> void:
	await rozmowa("bar.stolik")
	ustal("stolik")
	if not mam("liscik"):
		await daj("liscik")
		await rozmowa("bar.liscik")
