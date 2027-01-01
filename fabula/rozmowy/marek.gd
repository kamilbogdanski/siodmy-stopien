extends Scena
## Echo męża Nadii. Teksty: marek.txt obok.

func rozmawiaj() -> void:
	if raz("marek0"):
		await rozmowa("marek.pierwszy")
	if fakt("wyzn") and mam("notes") and raz("marekNotes"):
		await rozmowa("marek.notes_" + await wybierz([["„Byłeś na liście Wolskiego. Nikt cię nie zapytał o zgodę.”", "p"], ["„Nie, nic takiego.”", "n"]], "M",
				"Pan coś o mnie wie. Słyszę po głosie."))
		return
	if mam("kroki"):
		await rozmowa("marek.po_wyznaniu" if fakt("wyzn") else "marek.po_krokach")
		return
	var c: String = await wybierz([["„Powiedz mi tylko, jakie kroki słyszałeś.”", "l"],
			["„Powiedz, kto zepchnął tego człowieka.”", "r"], ["Nie męcz go teraz", "x"]], "M",
			"O tamtej nocy nie mogę mówić. Próbuję, ale słowa mi się urywają.")
	if c == "x":
		return
	if c == "r":
		ustal("marekZle")
		g.ciemno = true
		Dzwiek.graj("prad")
		await rozmowa("marek.zle")
		g.ciemno = false
		await rozmowa("marek.zle_po")
	await rozmowa("marek.kroki")
	await daj("kroki")
	Dzwiek.graj("telefon")
	await rozmowa("marek.telefon")
	await ui.pokaz_widok("telefon", "Telefon Nadii")
	await rozmowa("marek.telefon_lena")
