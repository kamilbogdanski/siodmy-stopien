extends RefCounted
## Wybory po odtworzeniu nocy. Każde ui.zakonczenie("nazwa") to zakończenie z opisy.gd.
## s to scena finału, jest_wera: gracz poznał Werę.

static func oskarzenie(s: Final, jest_wera: bool) -> void:
	await s.rozmowa("final.kto")
	match await s.wybierz([["Halski go zepchnął", "h"], ["Nadia Morawska jest winna", "n"], ["Zrobił to Marek, bo echo się zacięło", "m"],
			["Zrobiła to Wera Halska", "f"] if jest_wera else [], ["To był wypadek", "w"]], "-", "Wszyscy patrzyli na mnie i czekali."):
		"n": 
			await s.ui.zakonczenie("kobieta")
			return
		"m": 
			await s.ui.zakonczenie("maszyna")
			return
		"f":
			await s.ui.zakonczenie("zona")
			return
		"w":
			var u := false
			if s.fakt("oferta"):
				u = await s.wybierz([["Podpisuję i biorę jego nazwisko", "u"], ["Podpisuję i odchodzę", "o"]], "H",
						"Rozsądnie. Dokumenty na nazwisko Wolski mam w samochodzie. Bierze je pan?") == "u"
			await s.ui.zakonczenie("umowa" if u else "wypadek")
			return
	await s.rozmowa("final.halski")
	var trafione := 0
	for q in [["Dlaczego miałbym to zrobić?", ["raport", "tasma"], "final.p1"], ["Jak niby miałem tu wejść przed wypadkiem?", ["domofon"], "final.p2"],
			["Co mnie łączy z tym miejscem?", ["spinka", "fotografia"], "final.p3"]]:
		await s.ui.powiedz("H", q[0])
		var d := await s.ui.wybierz_dowod(q[0])
		var ok: bool = q[1].has(d)
		trafione += int(ok)
		Dzwiek.graj("trafienie" if ok else "pudlo", 0.0 if ok else 4.0)
		await s.rozmowa(q[2] + ("_tak" if ok else "_nie"))
	if trafione < 3:
		await s.ui.zakonczenie("nazwisko")
		return
	if jest_wera and s.wiem("dzwignia"):
		if await s.wybierz([["Powiedz, że światło zgasiła Wera", "w"], ["Przemilcz to", "m"]], "W", "I to już wszyscy, prawda?") == "w":
			s.ustal("weraWin")
			await s.rozmowa("final.wera_tak")
		else:
			await s.rozmowa("final.wera_nie")
	await s.rozmowa("final.potwierdzenie")
	if s.fakt("kaniaSw"):
		await s.rozmowa("final.kania")
	await s.rozmowa("final.koniec")
	var wszystko := Stan.komplet()
	var z: String = await s.wybierz([["Oddaję wszystko prokuratorowi", "wolski"], ["Oddaję kasetę tylko Lenie", "lena"] if s.mam("tasma") else [],
			["Przyjmuję ofertę Halskiego", "umowa"],
			["Przyjmuję propozycję Wery", "wera"] if s.fakt("weraWyzn") and not s.fakt("weraWin") else [], ["Zeznawać w sądzie jako ECHO-4", "swiadek", 1] if wszystko else []], "-",
			"Mam wszystkie dowody. I jest jeszcze coś, o czym Halski nie pomyślał: pamiętam tamtą noc. Mogę być świadkiem." if wszystko
			else "Mam jego twarz i jego wspomnienia. Ale tę decyzję podejmę sam.")
	await s.ui.zakonczenie(z)
