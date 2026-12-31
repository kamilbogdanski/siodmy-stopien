class_name Dziennik
extends Scena
## Cel pod nazwą miejsca i wpisy w zakładce „Sprawa”.

## Co gracz ma teraz zrobić (napis pod nazwą miejsca).
func cel() -> String:
	if not mam(["akta", "foto"]): return "Przejrzyj akta i zdjęcie na biurku"
	if not wiem("prad"): return "Otwórz tablicę i połącz akta ze zdjęciem"
	if not mam("automat") and not fakt("kod"): return "Rozejrzyj się po ulicy Nadbrzeżnej"
	if not fakt("kod"): return "Porozmawiaj z Brunem w barze"
	if not fakt("nadia0"): return "Wejdź do bramy, kod 1701. Czwarte piętro, lokal 14"
	if not mam("kroki"): return "Porozmawiaj z Nadią i Markiem. Sprawdź klatkę z latarką"
	if not fakt("lena0"): return "Wróć do biura, ktoś tam czeka"
	if not mam(["echo", "zgloszenie", "raport"]): return "Przeszukaj archiwum Pamięci"
	if not wiem("ja"): return "Sprawdź na tablicy, kto zginął na schodach" if mam("kapelusz") else "Obejrzyj kapelusz na wieszaku u Nadii"
	if not fakt("halski"): return "Wróć do Pamięci i porozmawiaj z Halskim"
	if not fakt("wyzn"): return "Porozmawiaj jeszcze raz z Nadią"
	if not mam("tasma"): return "Zajrzyj do Bruna albo idź od razu na schody"
	if fakt("wera1") and not fakt("weraWyzn") and mam(["udzialy", "liscik"]): return "Zapytaj Werę, gdzie była tamtej nocy"
	return "Idź na schody i odtwórz tamtą noc"

func wpisy() -> Array[String]:
	var l: Array[String] = ["Mam sprawdzić sprawę 114. Siedem lat temu ktoś zginął na schodach przy Nadbrzeżnej 7."]
	if wiem("prad"): l.append("W aktach jest nieprawda. Tamtej nocy na klatce był prąd.")
	if fakt("kod"): l.append("Bruno podał mi kod do bramy: 1701. To data tamtej nocy.")
	if fakt("wera0"): l.append("Przyszła do mnie kobieta imieniem Wera. Dawała pieniądze, żebym zostawił tę sprawę.")
	if mam("kroki"): l.append("Marek słyszał, jak dwie osoby wchodzą na górę, a schodzi tylko jedna.")
	if fakt("lena0"): l.append("Lena jest córką ofiary. Dała mi kartę do archiwum Pamięci.")
	if wiem("ja"): l.append("Ofiara to Tomasz Wolski. Ja jestem jego echem.")
	if fakt("halski"): l.append("Halski proponuje mi dokumenty Wolskiego, jeśli podpiszę, że to był wypadek.")
	if fakt("weraWyzn"): l.append("Wera przyznała, że to ona zgasiła światło. Proponuje mi układ.")
	if fakt("wyzn"): l.append("Nadia opowiedziała mi, co widziała.")
	if fakt("kania"): l.append("Sierżant Kania wpisał awarię do akt, bo podyktował mu ją Halski.")
	if mam("bilety"): l.append("Wolski miał bilety nad morze na następny ranek. Trzy.")
	if fakt("lenaS"): l.append("Lena przychodzi do mieszkania ojca na Sadowej. Niczego tam nie rusza.")
	if mam(["prawa", "rekawiczka"]): l.append("Druga rękawiczka do pary leżała w szufladzie Wery.")
	if fakt("grob"): l.append("Byłem na grobie Wolskiego. Ktoś przynosi mu kwiaty.")
	return l
