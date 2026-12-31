extends Scena
## Dyżurny z nocy 17 stycznia. Teksty: kania.txt obok.
## kania: przyznał się przy ladzie, kaniaC: rozmowa na cmentarzu już była, kaniaSw: przyjdzie na finał jako świadek.

func jest_na_cmentarzu() -> bool:
	return fakt("kania") and wiem("ja") and not fakt("kaniaC")

func rozmawiaj() -> void:
	if raz("kania0"):
		await rozmowa("kania.pierwszy")
	if fakt("kania"):
		if mam("czek") and raz("kaniaCz"):
			await rozmowa("kania.czek")
			return
		await rozmowa("kania.szuflada" if not mam("klucze") else "kania.czeka" if fakt("kaniaC") else "kania.klucze_ma")
		return
	var r := await ui.przesluchanie("P", [
		{t = "W protokole jest awaria światła, to była awaria. To stary dom, tam ciągle coś się psuje.",
			p = "kania.z1", e = {bezpiecznik = cios.bind("kania.z1_bezpiecznik", ["kaA"]), foto = cios.bind("kania.z1_foto", ["kaA"])}},
		{t = "Pojechaliśmy od razu, jak tylko przyszło zgłoszenie.",
			p = "kania.z2", e = {dyzur = cios.bind("kania.z2_dyzur", ["kaB"]), zgloszenie = cios.bind("kania.z2_zgloszenie", ["kaB"])}},
		{t = "Kim był ten człowiek, tego już nie pamiętam. Mamy dużo takich spraw.",
			p = "kania.z3", e = {kapelusz = cios.bind("kania.z3_kapelusz", ["kaC"])}},
		{t = "Żyję z pensji. Od nikogo nie wziąłem ani grosza.", jesli = mam.bind("czek"),
			p = "kania.z4", e = {czek = cios.bind("kania.z4_czek", ["kaA", "kaB", "kaniaCz"])}},
	], func(): return ile(["kaA", "kaB", "kaC"]) >= 2)
	if r == "out":
		await rozmowa("kania.koniec")
	if r != "ok":
		return
	await rozmowa("kania.pekl")
	var c: String = await wybierz([["„Mógł pan pojechać.”", "m"], ["„Dlaczego mi pan to mówi?”", "d"], ["Podnieś mu długopis", "p"]])
	ustal("kaniaO", c)
	await rozmowa("kania.odp_" + c)
	await rozmowa("kania.pekl_po")
	ustal("kania")

func przy_grobie() -> void:
	ustal("kaniaC")
	await rozmowa("kania.cmentarz")
	var c: String = await wybierz([["„Będę potrzebował świadka.”", "s"], ["„Chodźmy tam razem.”", "r"], ["Zostaw go samego", "z"]], "P",
			"Mogę coś jeszcze dla pana zrobić?")
	if c != "z":
		ustal("kaniaSw")
	await rozmowa("kania.cmentarz_" + c)
