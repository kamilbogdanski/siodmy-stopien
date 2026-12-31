extends Scena
## Córka ofiary. Teksty: lena.txt obok.

func w_barze() -> void:
	ustal("lenaBar")
	await rozmowa("lena.bar")

func rozmawiaj() -> void:
	if raz("lena0"):
		ustal("lenaBar")
		await rozmowa("lena.biuro")
		var c: String = await wybierz([["„Dlaczego miałbym się wycofać?”", "a"], ["„Pani mnie okłamuje.”", "b"],
				["„Przykro mi z powodu pani taty.”", "c"]])
		if c == "c":
			ustal("lenaPlus")
		await rozmowa("lena.odp_" + c)
		await daj("karta")
		await rozmowa("lena.karta")
		return
	if wiem("ja") and raz("lena2"):
		await rozmowa("lena.tuba")
		var c: String = await wybierz([["„Nie jestem twoim tatą.”", "n"], ["„Pamiętam twój rower. Czerwony, bez dzwonka.”", "r"],
				["Nic nie mów", "m"]])
		await rozmowa("lena.odp_" + c)
		return
	if fakt("wera1") and raz("lenaW"):
		await rozmowa("lena.wera")
		return
	await rozmowa("lena.kaseta" if mam("tasma") and not fakt("tape") else "lena.po_wyznaniu" if fakt("wyzn") else "lena.uwaga")

## Mieszkanie ojca na Sadowej.
func na_sadowej() -> void:
	ustal("lenaS")
	await rozmowa("lena.sadowa")
	if mam("bilety"):
		await rozmowa("lena.sadowa_bilety")
	var c: String = await wybierz([["„Które krzesło było jego?”", "k"], ["„Proszę usiąść. Zrobię herbatę.”", "h"],
			["„Powinna pani to mieszkanie sprzedać.”", "s"]], "L", "I co, znalazł pan coś?")
	if c == "h":
		ustal("lenaPlus")
	await rozmowa("lena.sadowa_" + c)
	await rozmowa("lena.sadowa_wie" if wiem("ja") else "lena.sadowa_nie")
