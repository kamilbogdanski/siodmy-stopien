extends Miejsce

func _init() -> void:
	nazwa = "Cmentarz za torami"

func otwarte() -> bool:
	return wiem("ja")

func wskazowka() -> String:
	return "Leży tam ktoś, kogo znam" if not mam(["lilie", "znicz"]) else ""

func ludzie() -> Array:
	return [{id = "kania", podpis = "Sierżant Kania", rozmowa = fabula.rozmowy.kania.przy_grobie}] if fabula.rozmowy.kania.jest_na_cmentarzu() else []

func wejscie() -> void:
	if raz("cme"):
		await rozmowa("cmentarz.intro")

func punkt_gro() -> void:
	if not raz("grob"):
		await rozmowa("cmentarz.grob_znowu")
		return
	await rozmowa("cmentarz.grob")
	var c: String = await wybierz([["Zdejmij kapelusz", "k"], ["„Znajdę go. Tego, który cię zepchnął.”", "o"], ["„Zajmę się Leną.”", "w"]])
	ustal("grobO", c)
	await rozmowa("cmentarz.grob_" + c)

func punkt_lil() -> void:
	if not mam("lilie"):
		await rozmowa("cmentarz.lilie")
	await daj("lilie")
	await rozmowa("cmentarz.lilie_po")

func punkt_zni() -> void:
	if not mam("znicz"):
		await rozmowa("cmentarz.znicz")
	await daj("znicz")
	await rozmowa("cmentarz.znicz_po")

func punkt_kap() -> void:
	await rozmowa("cmentarz.kaplica")

func punkt_law() -> void:
	await rozmowa("cmentarz.lawka")

func punkt_sas() -> void:
	await rozmowa("cmentarz.sasiad")
