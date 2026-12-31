class_name Wnioski
extends Scena
## Wnioski z tablicy. Funkcja wniosek_<id> odgrywa scenę po odkryciu, teksty tych scen są w wnioski.txt.

## z: para dowodów do połączenia. auto: tablica zamyka się sama. dodatkowy: żadne zakończenie go nie wymaga.
const LISTA := [
	{id = "prad", z = ["akta", "foto"], nazwa = "Prąd był", auto = false, dodatkowy = false,
		tekst = "W aktach jest awaria światła, a na zdjęciu świeci się przycisk windy. Ktoś wpisał do akt nieprawdę."},
	{id = "reka", z = ["akta", "bezpiecznik"], nazwa = "Światło ktoś zgasił", auto = false, dodatkowy = false,
		tekst = "Bezpieczniki są całe. Ktoś opuścił dźwignię, i to tylko dla czwartego i piątego piętra."},
	{id = "spotkanie", z = ["automat", "domofon"], nazwa = "Byli umówieni", auto = false, dodatkowy = false,
		tekst = "O 23.10 ofiara dzwoni do Halskiego. O 23.31 Halski wchodzi do budynku swoją kartą. A w aktach jest napisane, że przyjechał już po wszystkim."},
	{id = "dwoje", z = ["kroki", "porecz"], nazwa = "Ktoś go zepchnął", auto = false, dodatkowy = false,
		tekst = "Na górę weszły dwie osoby. Jedna próbowała złapać się poręczy, druga spokojnie zeszła na dół."},
	{id = "kobieta", z = ["rachunek", "liscik"], nazwa = "Czekał na kobietę", auto = false, dodatkowy = false,
		tekst = "Zamówił dwie herbaty, bo umówił się z kobietą, która podpisuje się literą W. Nie przyszła."},
	{id = "dzwignia", z = ["bezpiecznik", "rekawiczka"], nazwa = "Światło zgasiła kobieta", auto = false, dodatkowy = false,
		tekst = "Skrzynka wisi na czwartym piętrze, a Halski stał wtedy na piątym. Dźwignię opuścił ktoś w czarnych rękawiczkach. Potem wsiadł do windy."},
	{id = "wera", z = ["liscik", "udzialy"], nazwa = "W. to Wera Halska", auto = false, dodatkowy = false,
		tekst = "Podpis na akcie własności i litera na liściku są napisane tą samą ręką. Wera umówiła się z Wolskim, a trzy dni po jego śmierci dostała połowę firmy."},
	{id = "najemca", z = ["szuflada", "kapelusz"], nazwa = "To samo nazwisko", auto = false, dodatkowy = false,
		tekst = "W kapeluszu z mieszkania Nadii jest nazwisko Wolski. Na moim rachunku pod tuszem widać to samo."},
	{id = "klient", z = ["sekretarka", "karta"], nazwa = "Klientem jest córka", auto = false, dodatkowy = false,
		tekst = "Klient wiedział, który stopień skrzypi. To Lena Wolska, córka ofiary. Ona mnie wynajęła."},
	{id = "spin", z = ["spinka", "fotografia"], nazwa = "Spinka dyrektora", auto = false, dodatkowy = false,
		tekst = "Następnego ranka Halskiemu brakuje spinki. Od siedmiu lat leży pod siódmym stopniem."},
	{id = "motyw", z = ["raport", "automat"], nazwa = "Motyw", auto = false, dodatkowy = false,
		tekst = "Wolski miał raport, który mógł zniszczyć firmę. Zadzwonił i uprzedził o tym Halskiego. Dwadzieścia minut później Halski był na miejscu."},
	{id = "cena", z = ["umowa", "zgloszenie"], nazwa = "Za co zapłacili Nadii", auto = false, dodatkowy = false,
		tekst = "Człowiek na schodach jeszcze żył i mówił. Zamiast go ratować, zrobili mu skan. Nadia to widziała i dostała za milczenie siedem lat z Markiem."},
	{id = "ja", z = ["kapelusz", "echo"], nazwa = "To ja jestem ofiarą", auto = true, dodatkowy = false,
		tekst = "Tomasz Wolski umarł na tych schodach. Ja jestem jego echem. Uruchomili mnie trzy tygodnie temu."},
	{id = "glos", z = ["tasma", "raport"], nazwa = "Nagranie potwierdza raport", auto = false, dodatkowy = false,
		tekst = "Na taśmie Wolski sam mówi, z kim się spotka i dlaczego. Nikt już nie powie, że to był wypadek."},
	{id = "dyktando", z = ["akta", "dyzur"], nazwa = "Awarię ktoś podyktował", auto = false, dodatkowy = true,
		tekst = "Awaria światła trafiła do akt przez telefon. Zadzwonił Halski, a dyżurny zapisał słowo w słowo. Nikt niczego nie sprawdzał."},
	{id = "protokol", z = ["dyzur", "czek"], nazwa = "Kupiony protokół", auto = false, dodatkowy = true,
		tekst = "Halski podyktował wpis, a następnego dnia wypisał czek na nazwisko dyżurnego. Pięć tysięcy za jedno zdanie w książce."},
	{id = "wyjazd", z = ["bilety", "liscik"], nazwa = "Chciał ją zabrać ze sobą", auto = false, dodatkowy = true,
		tekst = "Trzy bilety: dla niego, dla Leny i dla W. O 22.50 chciał jej to powiedzieć. Nie przyszła, więc poszedł sam na schody."},
	{id = "para", z = ["rekawiczka", "prawa"], nazwa = "Rękawiczka Wery", auto = false, dodatkowy = true,
		tekst = "Lewa leżała w windzie na Nadbrzeżnej, prawa w szufladzie Wery Halskiej. To jedna para."},
	{id = "kwiaty", z = ["lilie", "udzialy"], nazwa = "Kwiaty od wspólniczki", auto = false, dodatkowy = true,
		tekst = "Pierwsze lilie zamówiła 20 stycznia, tego samego dnia, w którym dostała połowę firmy. Od tamtej pory płaci co miesiąc."},
	{id = "jasno", z = ["znicz", "zgloszenie"], nazwa = "Ktoś zapalił mu światło", auto = false, dodatkowy = true,
		tekst = "Przed śmiercią prosił o światło i nikt mu go nie zapalił. Nadia o tym pamięta i teraz pali mu znicz na grobie."},
	{id = "numer212", z = ["notes", "umowa"], nazwa = "Marek się nie zgodził", auto = false, dodatkowy = true,
		tekst = "Marek jest na liście Wolskiego jako ostatni. Nadia podpisała umowę, bo powiedzieli jej, że on tego chciał."},
]


func wniosek_prad() -> void:
	await rozmowa("wnioski.prad")

func wniosek_dzwignia() -> void:
	await rozmowa("wnioski.dzwignia")

func wniosek_najemca() -> void:
	await rozmowa("wnioski.najemca")

func wniosek_ja() -> void:
	Dzwiek.graj("serce")
	await rozmowa("wnioski.ja")
	Dzwiek.graj("serce")
	ustal("ja")
