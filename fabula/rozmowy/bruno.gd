extends Scena
## Barman. Teksty: bruno.txt obok.

func rozmawiaj() -> void:
	if raz("bruno0"):
		await rozmowa("bruno.pierwszy")
	if wiem("ja") and not mam("tasma"):
		await rozmowa("bruno.kaseta")
		await daj("tasma")
		await rozmowa("bruno.kaseta_po")
		return
	if fakt("kod"):
		await rozmowa("bruno.po_kasecie" if mam("tasma") else "bruno.po_kodzie")
		if not mam("tasma") and fakt("wera1") and raz("brunoW"):
			await rozmowa("bruno.wera")
		return
	if await wybierz([["Zapytaj o sprawę 114", "a"], ["Na razie o nic nie pytaj", "x"]], "B",
			"Pytaj, tylko ja mam słabą pamięć. W tej okolicy tak jest zdrowiej.") == "x":
		return
	var r := await ui.przesluchanie("B", [
		{t = "Siedemnastego stycznia? Prawie nikogo, było pusto. Lało tak, że ludzie siedzieli w domach.",
			p = "bruno.z1", e = {automat = _bruno_mowi}},
		{t = "Tego, co spadł, nie znałem. Podobno jakiś urzędnik.",
			p = "bruno.z2", e = {foto = rozmowa.bind("bruno.z2_foto"), automat = _bruno_mowi}},
		{t = "O jedenastej zamknąłem bar i poszedłem spać.",
			p = "bruno.z3", e = {automat = _bruno_mowi}},
		{t = "Pod stolikiem? Dzieciaki coś tam ciągle wydrapują. Nie czytam tego.", jesli = fakt.bind("stolik"),
			p = "bruno.z4", e = {automat = _bruno_mowi}},
	], fakt.bind("kod"))
	if r == "out":
		await rozmowa("bruno.koniec")

func _bruno_mowi() -> void:
	await rozmowa("bruno.automat")
	await daj("rachunek")
	await rozmowa("bruno.kod")
	ustal("kod")
	ui.dymek("Kod do bramy: 1701")
