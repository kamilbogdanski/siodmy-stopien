extends Miejsce

func _init() -> void:
	nazwa = "Ulica Nadbrzeżna"

func otwarte() -> bool:
	return wiem("prad")

func wejscie() -> void:
	if raz("ul"):
		await rozmowa("ulica.intro")
		if raz("latarka"):
			ui.dymek("Masz latarkę. Włącz ją i podejdź bliżej, a zobaczysz ukryte ślady")

func punkt_aut() -> void:
	if not mam("automat"):
		await rozmowa("ulica.automat")
	await daj("automat")
	await rozmowa("ulica.automat_po")

func punkt_dom() -> void:
	if not mam("domofon"):
		await rozmowa("ulica.domofon")
	await daj("domofon")

func punkt_pla() -> void:
	await ui.pokaz_widok("reklama", "Reklama Pamięci")
	await rozmowa("ulica.reklama")

func punkt_wit() -> void:
	await ui.pokaz_widok("witryna", "Witryna baru")
	await rozmowa("ulica.witryna")

func punkt_gra() -> void:
	await rozmowa("ulica.napis")

func punkt_sam() -> void:
	ui.samochod.call_deferred()

func punkt_bra() -> void:
	if fakt("kod"):
		g.idz_do.call_deferred("schody")
	else:
		await rozmowa("ulica.brama")
