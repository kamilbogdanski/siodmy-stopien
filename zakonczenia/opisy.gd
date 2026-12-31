class_name Zakonczenia
extends RefCounted
## Teksty dziesięciu zakończeń. Które kiedy wypada, opisuje SCIEZKI.md, a wybory są w sciezki.gd.

## klucz: [tytuł, [akapity]]
const LISTA := {
	"wypadek": ["Wypadek", [
		"Podpisałem. Pięć zdań, ta sama pieczątka co siedem lat temu.",
		"Lena nic nie powiedziała. Zeszła po schodach i nawet się nie obejrzała.",
		"Rano znów zadzwonił telefon. Tym razem zdążyłem odebrać. Ktoś w słuchawce prosił, żeby zapalić światło.",
	]],
	"kobieta": ["Nadia", [
		"Nadia się nie broniła. Od siedmiu lat czekała, aż ktoś po nią przyjdzie.",
		"Marka wyłączyli tego samego dnia w południe. Technik mówił, że do końca o nią pytał.",
		"Halski przysłał mi kwiaty. W kopercie był czek i podziękowanie za współpracę.",
	]],
	"maszyna": ["Usterka", [
		"W aktach napisali, że zawiniło uszkodzone echo. Firma przeprosiła klientów.",
		"Marek się nie bronił, bo nie umiał. Nadia zapytała tylko, czy ze mną zrobią to samo.",
		"Tydzień później zaczęli sprawdzać pozostałe echa. Mój numer też był na liście.",
	]],
	"nazwisko": ["Za mało dowodów", [
		"Miałem rację, ale nie umiałem tego udowodnić.",
		"Halski wyszedł przed południem. Sąd uznał, że echo nie może nikogo oskarżać, a reszta to za mało.",
		"Lena powiesiła na moich drzwiach tabliczkę z nazwiskiem. Powiedziała, żebym spróbował jeszcze raz, kiedy będę miał wszystko.",
	]],
	"zona": ["Szukajcie kobiety", [
		"Wera wysłuchała mnie do końca i nawet zaklaskała. Powiedziała, że zgaszone światło to jeszcze nie morderstwo.",
		"Halski zeznawał przeciwko niej, ona przeciwko niemu i sąd nie uwierzył nikomu.",
		"Raz w roku przychodzi od niej kartka z miejsca, gdzie nigdy nie pada. Zawsze jest na niej ślad szminki. Adresu nie ma nigdy.",
	]],
	"wera": ["Kobieta w czerni", [
		"Wera zeznawała tak pięknie, że sędzia dwa razy prosił o przerwę. Halski dostał dożywocie. O dźwigni nikt nie wspomniał.",
		"Firma należy teraz do niej. Echa działają, Marek też, a ja mam pokój z widokiem na rzekę, której dawno nie ma.",
		"Czasem budzę się w nocy, a ona siedzi w fotelu i na mnie patrzy. Na szyi nosi mały kluczyk. Kiedyś zapytałem, do czego jest. „Do ciebie, kochany”.",
	]],
	"wolski": ["Sprawa Wolskiego", [
		"Kaseta, dokumenty, spinka i zeznanie Nadii. Prokurator czytał to do rana.",
		"Halski dostał dwadzieścia pięć lat. Sąd kazał też wyłączyć wszystkie echa, siedemnastego stycznia o północy.",
		"Nadia i Marek tańczyli tego wieczoru w kuchni. Ja siedziałem z Leną na siódmym stopniu. Kiedy zgasło światło, trzymała mnie za rękę.",
	]],
	"umowa": ["Nowe życie", [
		"Nazywam się Tomasz Wolski. Mam dowód, mieszkanie i emeryturę. W papierach wszystko się zgadza.",
		"Lena przyszła tylko raz. Słyszałem, jak stoi za drzwiami. Nie zadzwoniła.",
		"W nocy śnią mi się kroki na schodach. Dwie osoby idą na górę. Zawsze budzę się, zanim jedna z nich zejdzie.",
	]],
	"lena": ["Halo, Lena?", [
		"Oddałem jej kasetę i wyszedłem. Raport nie trafił do sądu. Lena położyła go Halskiemu na biurku i dała mu dzień na złożenie dymisji.",
		"Nikogo nie wyłączyli. Ale Halski też nie poszedł siedzieć. Mieszka sam w wielkim domu i nikt go nie odwiedza.",
		"Wieczorem do niej zadzwoniłem. „Halo, Lena?”. Długo się nie odzywała. A potem zapytała, czy nadal słodzę dwie kostki.",
	]],
	"swiadek": ["Świadek ECHO-4", [
		"Stanąłem przed sądem w jego płaszczu i przedstawiłem się: ECHO-4. Sędzia poprosił, żebym powtórzył.",
		"Opowiedziałem, co pamiętam. Ciemność, czyjeś ręce na plecach i to, jak prosiłem, żeby zapalić światło. Powiedziałem też, że echa to nie dowody. Jesteśmy świadkami.",
		"Halski dostał wyrok za zabójstwo i za dwieście dwanaście nielegalnych kopii. Ech nie wyłączono, bo świadków się nie wyłącza.",
		"Lena naprawiła siódmy stopień. Trochę mi brakuje tego skrzypienia. Na drzwiach biura wisi nowa tabliczka: „ECHO-4, detektyw”. A Bruno dopisał mi w barze: „na kreskę też może być”.",
	]],
}

## Zdanie o Werze przed ostatnim akapitem zakończeń wolski, swiadek i lena.
const WERA_ZATRZYMANA := "Werę zatrzymali na dworcu. Miała bilet w jedną stronę i dwie walizki. Druga była pusta. Powiedziała, że to na mnie czekała."
const WERA_WYJECHALA := "Wera Halska wyjechała jeszcze tej samej nocy. Na moim biurku zostawiła kieliszek ze śladem szminki. Pełny."


static func dopisek_o_werze(klucz: String) -> String:
	if not klucz in ["wolski", "swiadek", "lena"] or not (Stan.fakt("wera0") or Stan.fakt("wera1")):
		return ""
	return WERA_ZATRZYMANA if Stan.fakt("weraWin") and klucz != "lena" else WERA_WYJECHALA
