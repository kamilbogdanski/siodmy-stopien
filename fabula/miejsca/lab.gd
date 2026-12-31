extends Miejsce

func _init() -> void:
	nazwa = "Pamięć, archiwum"

func otwarte() -> bool:
	return mam("karta")

func wskazowka() -> String:
	return "Halski czeka na ciebie" if wiem("ja") and not fakt("halski") else ""

func ludzie() -> Array:
	return [{id = "halski", podpis = "Halski", rozmowa = fabula.rozmowy.halski.rozmawiaj}] if fakt("halski") else []

func wejscie() -> void:
	if raz("lab"):
		await rozmowa("lab.intro")
	elif wiem("ja") and raz("halski"):
		g.odswiez()
		await rozmowa("halski.wejscie")
		await fabula.rozmowy.halski.rozmawiaj(true)

func punkt_ter() -> void:
	await daj("raport")
	await rozmowa("lab.raport")

func punkt_reg() -> void:
	await daj("zgloszenie")
	await rozmowa("lab.karty")

func punkt_tub() -> void:
	await daj("echo")
	await rozmowa("lab.tuba")

func punkt_fot() -> void:
	await rozmowa("lab.fotel")

func punkt_jub() -> void:
	await daj("fotografia")
	await rozmowa("lab.jubileusz")

func punkt_biu() -> void:
	if not fakt("wera1") and not fakt("halski"):
		await rozmowa("lab.biurko_zamkniete")
		return
	await daj("udzialy")
	await rozmowa("lab.biurko_halski" if fakt("halski") else "lab.biurko")

func punkt_ser() -> void:
	await rozmowa("lab.szafy")
