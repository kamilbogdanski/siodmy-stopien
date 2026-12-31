extends Scena
## Sąsiadka spod czternastki. Teksty: nadia.txt obok.

func rozmawiaj() -> void:
	if fakt("wyzn"):
		if mam("znicz") and raz("nadiaZnicz"):
			await rozmowa("nadia.znicz")
		await rozmowa("nadia.po_wyznaniu")
		return
	if wiem("cena"):
		await _wyznanie_nadii()
		return
	if fakt("nadiaPek"):
		await rozmowa("nadia.po_peknieciu")
		return
	await rozmowa("nadia.start")
	var rysy := [0]
	var rysa := func(klucz: String) -> void:
		await rozmowa(klucz)
		rysy[0] += 1
		if rysy[0] >= 2:
			ustal("nadiaPek")
	var r := await ui.przesluchanie("N", [
		{t = "Tamtej nocy spałam. Obudziły mnie dopiero syreny karetki.",
			p = "nadia.z1", e = {kapelusz = rysa.bind("nadia.z1_kapelusz"), automat = rysa.bind("nadia.z1_automat")}},
		{t = "Światło zgasło w całym domu. Była burza, a instalacja jest stara.",
			p = "nadia.z2", e = {bezpiecznik = rysa.bind("nadia.z2_bezpiecznik"), foto = rysa.bind("nadia.z2_foto")}},
		{t = "Nikogo obcego nie widziałam. Miałam zamknięte drzwi.",
			p = "nadia.z3", e = {domofon = rysa.bind("nadia.z3_domofon"), spinka = rysa.bind("nadia.z3_spinka")}},
		{t = "Marek jest chory. Nic nie pamięta. Proszę go nie męczyć.", p = "nadia.z4"},
	], fakt.bind("nadiaPek"))
	if r == "ok":
		await rozmowa("nadia.pekla")
	elif r == "out":
		await rozmowa("nadia.koniec")

func _wyznanie_nadii() -> void:
	await rozmowa("nadia.wyznanie")
	var c: String = await wybierz([["„Mógł przeżyć. Wystarczyło zadzwonić po karetkę.”", "z"],
			["„To nie pani go zepchnęła.”", "w"], ["Wypij herbatę i nic nie mów", "m"]])
	ustal("nadiaO", c)
	await rozmowa("nadia.odp_" + c)
	await rozmowa("nadia.wyznanie_po")
	ustal("wyzn")
