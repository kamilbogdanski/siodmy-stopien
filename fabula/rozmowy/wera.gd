extends Scena
## Żona Halskiego. Teksty: wera.txt obok.

## Pierwsza wizyta: staje w drzwiach biura, kiedy detektyw chce wyjść.
func wchodzi_do_biura() -> void:
	await ui.zaslona(true)
	Dzwiek.graj("drzwi")
	g.bohater.ustaw(Vector3(-0.9, 0, 1.95), -PI / 2 - 0.37)
	ustal("weraTu")
	g.odswiez()
	await Stan.czekaj(0.3)
	await ui.zaslona(false)
	Dzwiek.graj("zapalniczka")
	await rozmowa("wera.wejscie")
	var c: String = await wybierz([["Podaj jej ogień", "o"], ["„Kim pani jest?”", "k"], ["„Biuro jest zamknięte.”", "z"]])
	await rozmowa("wera.odp1_" + c)
	await rozmowa("wera.oferta")
	c = await wybierz([["Weź kopertę", "b"], ["Oddaj kopertę", "o"]], "W", "To jak, umawiamy się?")
	if c == "b":
		ustal("weraKasa")
	await rozmowa("wera.kasa_" + c)
	await rozmowa("wera.wyjscie")
	ustal("wera0")
	Stan.fakty.erase("weraTu")

func rozmawiaj() -> void:
	if wiem("ja") and raz("wera2"):
		ustal("wera1")
		await rozmowa("wera.ja")
		var c: String = await wybierz([["„Brzmi pięknie.”", "y"], ["„On na panią czekał. Przy tamtym stoliku.”", "n"], ["Odsuń jej rękę", "o"]])
		ustal("weraO", c)
		await rozmowa("wera.odp3_" + c)
		await rozmowa("wera.ja_po")
	elif raz("wera1"):
		await rozmowa("wera.bar")
		var c: String = await wybierz([["„Kim on dla pani był?”", "k"], ["„Kogo się pani boi?”", "b"], ["„Mówi pani o nim, a patrzy na mnie.”", "p"]])
		await rozmowa("wera.odp2_" + c)
		await rozmowa("wera.bar_po")
	elif fakt("weraWyzn"):
		await rozmowa("wera.czeka")
	elif not wiem("ja"):
		await rozmowa("wera.przed")
	elif not mam("liscik") and not mam("rekawiczka") and not mam("udzialy"):
		await rozmowa("wera.nic")
	else:
		await _przesluchaj_were()

func _przesluchaj_were() -> void:
	await rozmowa("wera.start")
	var r := await ui.przesluchanie("W", [
		{t = "Tamtej nocy byłam w domu. Janusz wrócił nad ranem i od razu poszedł spać.",
			p = "wera.z1", e = {prawa = cios.bind("wera.z1_prawa", ["weraA"]), rekawiczka = cios.bind("wera.z1_rekawiczka", ["weraA"])}},
		{t = "Nie byłam z nim umówiona. Nie wiedziałam nawet, że siedzi wtedy w tym barze.",
			p = "wera.z2", e = {bilety = cios.bind("wera.z2_bilety", ["weraB"]), liscik = cios.bind("wera.z2_liscik", ["weraB"]), rachunek = cios.bind("wera.z2_rachunek", ["weraB"])}},
		{t = "Nic na jego śmierci nie zyskałam. Straciłam go tak samo jak wszyscy.",
			p = "wera.z3", e = {lilie = cios.bind("wera.z3_lilie", ["weraC"]), udzialy = cios.bind("wera.z3_udzialy", ["weraC"])}},
		{t = "Na tej klatce światło gasło co tydzień. To stary dom.",
			p = "wera.z4", e = {bezpiecznik = cios.bind("wera.z4_bezpiecznik", ["weraA"]), rekawiczka = cios.bind("wera.z4_rekawiczka", ["weraA"])}},
	], func(): return ile(["weraA", "weraB", "weraC"]) >= 2)
	if r == "ok":
		await rozmowa("wera.wyznanie")
		ustal("weraWyzn")
	elif r == "out":
		await rozmowa("wera.koniec")
