extends Miejsce

func _init() -> void:
	nazwa = "Klatka schodowa, czwarte piętro"

func otwarte() -> bool:
	return fakt("kod")

func wskazowka() -> String:
	return "Tu wszystko się wyjaśni" if fakt("halski") and fakt("wyzn") else ""

func wejscie() -> void:
	if raz("sch"):
		await rozmowa("schody.intro")

func punkt_bez() -> void:
	await daj("bezpiecznik")
	await rozmowa("schody.bezpieczniki")

func punkt_kre() -> void:
	if fakt("halski") and fakt("wyzn"):
		await fabula.final.zacznij()
	else:
		await ui.pokaz_dowod("kreda")
		await ui.pokaz_widok("okno_schody", "Widok z półpiętra")
	await rozmowa("schody.obrys")

func punkt_por() -> void:
	await daj("porecz")
	await rozmowa("schody.porecz")

func punkt_spi() -> void:
	await daj("spinka")
	await rozmowa("schody.spinka")

func punkt_rek() -> void:
	await daj("rekawiczka")
	await rozmowa("schody.rekawiczka")

func punkt_win() -> void:
	await rozmowa("schody.winda")
