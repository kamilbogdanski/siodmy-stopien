extends Miejsce

func _init() -> void:
	nazwa = "Biuro detektywa"

func wskazowka() -> String:
	return "Ktoś tu na ciebie czeka" if not fakt("lena0") and mam("kroki") else ""

func dostepny(punkt: String) -> bool:
	return wiem("prad") if punkt == "wyj" else true

func ludzie() -> Array:
	if fakt("weraTu"):
		return [{id = "wera", podpis = "Wera", rozmowa = func(): pass}]
	if mam("kroki") and not (fakt("lena0") and not fakt("halski")):
		return [{id = "lena", podpis = "Lena", rozmowa = fabula.rozmowy.lena.rozmawiaj}]
	return []

func wejscie() -> void:
	if raz("intro"):
		Dzwiek.graj("telefon")
		await rozmowa("biuro.intro")

func punkt_sek() -> void:
	await daj("sekretarka")
	if raz("sek"):
		await rozmowa("biuro.sekretarka")

func punkt_akta() -> void:
	await daj("akta")
	await rozmowa("biuro.akta")

func punkt_foto() -> void:
	await daj("foto")
	await rozmowa("biuro.foto")

func punkt_szu() -> void:
	await daj("szuflada")
	await rozmowa("biuro.szuflada")

func punkt_tab() -> void:
	await rozmowa("biuro.tablica")
	ui.tablica.call_deferred()

func punkt_okno() -> void:
	await ui.pokaz_widok("okno_biuro", "Widok z okna")
	await rozmowa("biuro.okno")

func punkt_kan() -> void:
	await rozmowa("biuro.kanapa")

func punkt_tv() -> void:
	await ui.pokaz_widok("telewizor", "Wiadomości")
	await rozmowa("biuro.telewizor")

func punkt_wyj() -> void:
	if not fakt("wera0") and not mam("kroki"):
		await fabula.rozmowy.wera.wchodzi_do_biura()
	g.idz_do.call_deferred("ulica")
