class_name Dowody
extends RefCounted
## Dowody. Kolejność na liście to kolejność na tablicy.
## Obraz dowodu leży w grafika/dowody/<klucz>.webp.

## klucz: [nazwa, opis]
const LISTA := {
	"akta": ["Akta sprawy 114", "Zgon na schodach, 17 stycznia. Przyczyna: upadek po awarii światła. Świadków brak. Nazwisko ofiary jest zamalowane."],
	"foto": ["Zdjęcie z klatki", "Półpiętro i obrys kredą. W głębi świeci się przycisk windy."],
	"szuflada": ["Rachunek za czynsz", "Wynajmuję to biuro od dwudziestu jeden dni. Nazwisko osoby, która płaci, jest zamalowane."],
	"sekretarka": ["Wiadomość od klienta", "Zniekształcony głos: „Proszę sprawdzić, czy na pewno spadł”."],
	"automat": ["Wydruk z automatu", "23.10: rozmowa z prywatnym numerem Halskiego, minuta i cztery sekundy. 23.58: rozmowa z firmą Pamięć."],
	"domofon": ["Rejestr domofonu", "23.31: wejście na kartę numer 01, dyrekcja."],
	"rachunek": ["Zeszyt Bruna", "22.50: Tomek W., dwie herbaty, czeka na kogoś. 23.10: poszedł zadzwonić. Nie wrócił po resztę."],
	"bezpiecznik": ["Skrzynka bezpieczników", "Bezpieczniki są całe. Dźwignię ktoś opuścił ręką, widać starty kurz."],
	"porecz": ["Rysy na poręczy", "Pięć śladów po paznokciach, od spodu. Ktoś próbował się utrzymać."],
	"spinka": ["Spinka do mankietu", "Mosiądz i granatowa emalia, znak firmy Pamięć. Leżała pod siódmym stopniem."],
	"kroki": ["Kroki, które słyszał Marek", "Dwie osoby weszły na górę. Na dół zeszła jedna i wcale się nie spieszyła."],
	"umowa": ["Umowa Nadii", "Siedem lat darmowej opieki nad echem Marka. W zamian Nadia nikomu nie powie, co widziała."],
	"kapelusz": ["Kapelusz z wieszaka", "Przy wstążce jest karteczka: T. Wolski. Pasuje na mnie idealnie."],
	"karta": ["Karta Leny", "Przepustka na nocną zmianę w archiwum Pamięci. Lena Wolska."],
	"zgloszenie": ["Karta wyjazdu Pamięci", "00.09: oddycha, przytomny, prosi o światło. 00.14: skan. 00.31: zgon. Karetki nikt nie wezwał."],
	"echo": ["Tabliczka na tubie", "ECHO-4. Skopiowano z: Tomasz Wolski. Uruchomiono dwadzieścia jeden dni temu."],
	"raport": ["Raport z audytu", "Dwieście dwanaście ech zrobionych bez zgody. Podpisał T. Wolski. Miał go oddać dyrektorowi 17 stycznia wieczorem."],
	"fotografia": ["Zdjęcie z jubileuszu", "18 stycznia rano. Dyrektor Halski się uśmiecha. Przy lewym mankiecie brakuje mu spinki."],
	"liscik": ["Liścik spod blatu", "„Dziś, 22.50, przy oknie. Przyniosę resztę papierów. W.” Pod spodem ślad szminki."],
	"rekawiczka": ["Damska rękawiczka", "Czarna, lewa. Wpadła za listwę w windzie. Na palcach ma szary kurz, taki sam jak na skrzynce bezpieczników."],
	"udzialy": ["Akt własności", "20 stycznia, trzy dni po śmierci Wolskiego. Janusz Halski oddaje żonie Werze połowę firmy. W podziękowaniu."],
	"tasma": ["Kaseta „Dla Lenki”", "Wolski nagrał ją i zostawił u Bruna, zanim poszedł na schody."],
	"dyzur": ["Książka dyżurów", "17 stycznia, wpis z 00.35: „Dzwonił dyr. Halski. Wypadek, awaria światła”. Radiowóz wysłano po pierwszej."],
	"klucze": ["Klucze z depozytu", "Dwa klucze i adres: Sadowa 12, mieszkanie 3. Przez siedem lat nikt się po nie nie zgłosił."],
	"bilety": ["Trzy bilety", "Pociąg nad morze, 18 stycznia, 6.15, w jedną stronę. Dwa normalne i jeden szkolny."],
	"notes": ["Notes Wolskiego", "Lista ech zrobionych bez zgody. Ostatni numer, 212: M. Morawski, „żona myśli, że się zgodził”."],
	"czek": ["Książeczka czekowa", "18 stycznia, dzień po śmierci Wolskiego: Z. Kania, pięć tysięcy, „drobne naprawy”."],
	"prawa": ["Prawa rękawiczka", "Czarna, damska, z szuflady w sypialni Wery Halskiej. Lewej do pary nie ma."],
	"lilie": ["Kartonik z kwiaciarni", "Białe lilie na grób Wolskiego, co miesiąc, siedemnastego. Pierwsze zamówienie: 20 stycznia. Rachunek płaci W. H."],
	"znicz": ["Znicz", "Na szkle karteczka: „Żeby miał jasno. N.”"],
}

## Rozszerzają śledztwo, ale żadne zakończenie ich nie wymaga.
const DODATKOWE: Array[String] = ["dyzur", "klucze", "bilety", "notes", "czek", "prawa", "lilie", "znicz"]
