extends Scena
## Dyrektor Pamięci. Teksty: halski.txt obok.

func rozmawiaj(pierwsza := false) -> void:
	if not pierwsza and fakt("halDone"):
		await rozmowa("halski.czeka")
		return
	var r := await ui.przesluchanie("H", [
		{t = "Przyjechałem na Nadbrzeżną dopiero po zgłoszeniu. Chwilę po północy, razem z ekipą.",
			p = "halski.z1", e = {dyzur = cios.bind("halski.z1_dyzur", ["halA"]), czek = cios.bind("halski.z1_czek", ["halA"]),
				domofon = cios.bind("halski.z1_domofon", ["halA"])}},
		{t = "Pan Wolski zmarł na miejscu. Nie dało się nic zrobić.",
			p = "halski.z2", e = {zgloszenie = cios.bind("halski.z2_karta", ["halB"])}},
		{t = "Lubiłem go. Rzetelny pracownik. O nic się nie spieraliśmy.",
			p = "halski.z3", e = {raport = cios.bind("halski.z3_raport", ["halC"])}},
		{t = "Moja żona nic o tym nie wie. Proszę jej w to nie mieszać.", jesli = mam.bind("udzialy"),
			p = "halski.zona", e = {udzialy = cios.bind("halski.zona_akt", ["halC"])}},
		{t = "Spinki do mankietów? Mam kilkanaście par. Dlaczego pan pyta?", jesli = mam.bind("spinka"),
			p = "halski.z4", e = {spinka = cios.bind("halski.z4_spinka", ["halA"])}},
	], func(): return ile(["halA", "halB", "halC"]) >= 2)
	ustal("halDone")
	await rozmowa("halski.pekl" if r == "ok" else "halski.koniec")
	await rozmowa("halski.oferta")
	ustal("oferta")
