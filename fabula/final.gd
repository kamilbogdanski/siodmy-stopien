class_name Final
extends Scena
## Ostatnia scena na schodach. Teksty: final.txt obok. Wybory po odtworzeniu nocy: zakonczenia/sciezki.gd.

const ZDARZENIA: Array[String] = ["Wolski dzwoni z budki do Halskiego", "Halski wchodzi do bramy na kartę 01", "Gaśnie światło na dwóch piętrach",
	"Wolski spada z siódmego stopnia", "Nadia dzwoni z budki do Pamięci", "Skan na schodach zamiast karetki"]
const PODPOWIEDZI: Array[String] = ["Najpierw był telefon. Godzina jest na wydruku z automatu.", "Halski wszedł, zanim zgasło światło. Domofon to zapisał.",
	"Marek najpierw słyszał zgrzyt dźwigni, a dopiero potem upadek.", "Było już ciemno, słychać było głosy, a potem ktoś spadł.",
	"Dwie minuty przed północą Nadia była już w budce.", "Zostało to, co zrobili, zamiast wezwać karetkę."]

func zacznij() -> void:
	if not wiem("dwoje") or not wiem("spotkanie"):
		if await wybierz([["Zaczynam mimo wszystko", "t"], ["Jeszcze nie, wrócę do tablicy", "n"]], "-",
				"Mam jeszcze za mało wniosków i mogą mi nie uwierzyć. Zacząć mimo to?") == "n":
			return
	elif await wybierz([["Zaczynam", "t"], ["Jeszcze nie", "n"]], "-",
			"Zadzwonię po wszystkich i odtworzę tamtą noc. Potem nie będzie już powrotu do śledztwa.") == "n":
		return
	await ui.zaslona(true)
	g.cele.clear()
	g.bohater.ustaw(Vector3(0.2, 0, 0.6), PI * 0.8)
	var halski := _ustaw("halski", Vector3(2.5, 3.4, -2.8), -1.6)
	_ustaw("nadia", Vector3(-2.0, 0, 2.2), 1.5)
	_ustaw("lena", Vector3(1.4, 0, 1.0), 2.4)
	_ustaw("marek", Vector3(-2.3, 0, 1.2), 1.5)
	if fakt("wera1"):
		ustal("wera0")
	var jest_wera := fakt("wera0")
	if jest_wera:
		_ustaw("wera", Vector3(2.9, 3.4, -3.0), -1.6)
	g.swiatlo_wlaczone = false
	g.skupienie = Vector3(-0.8, 1.6, -1.8)
	await ui.zaslona(false)
	await rozmowa("final.start")
	# układanie przebiegu nocy
	var k := 0
	while k < 6:
		var reszta: Array = ZDARZENIA.slice(k)
		var dobra: String = reszta.pop_front()
		reszta.shuffle()
		reszta = reszta.slice(0, 3) + [dobra]
		reszta.shuffle()
		var a: String = await ui.wybierz(reszta.map(func(t): return [t, t]), "-", "A co było potem?" if k else "Po kolei. Co wydarzyło się najpierw?")
		if a == dobra:
			k += 1
			Dzwiek.graj("wniosek")
		else:
			Dzwiek.graj("pudlo", 4.0)
			await rozmowa("final.nie_tak", {podpowiedz = PODPOWIEDZI[k]})
	await rozmowa("final.pokaz")
	ui.zamknij_rozmowe()
	await _odtworz_noc(halski)
	await load("res://zakonczenia/sciezki.gd").oskarzenie(self, jest_wera)


func _ustaw(id: String, p: Vector3, kat: float) -> Postac:
	var o := g.stworz_postac(id).ustaw(p, kat)
	o.wpatrzony = false
	g.osoby[id] = o
	return o


## Tamta noc odegrana na schodach: rozmowa, ciemność, pchnięcie i upadek.
func _odtworz_noc(halski: Postac) -> void:
	var wolski := g.stworz_postac("tomasz").ustaw(Vector3(0.9, 3.3, -2.9), PI / 2)
	wolski.wpatrzony = false
	g.osoby["wolski"] = wolski
	halski.ustaw(Vector3(1.4, 3.4, -2.9), -PI / 2)
	await Stan.czekaj(0.9)
	await rozmowa("final.o1")
	await rozmowa("final.o2")
	g.ciemno = true
	Dzwiek.graj("prad")
	await Stan.czekaj(0.9)
	var wera: Postac = g.osoby.get("wera") if wiem("dzwignia") else null
	if wera:
		wera.ustaw(Vector3(-2.3, 0, -0.1), -PI / 2)
	await rozmowa("final.o3a" if wera else "final.o3b")
	ui.zamknij_rozmowe()
	g.skupienie = Vector3(-0.2, 2.4, -2.9)
	halski.ustaw(Vector3(1.2, 3.35, -2.9), -PI / 2)
	halski.poza = "pcha"
	Dzwiek.graj("lomot")
	await Stan.czekaj(0.12)
	wolski.poza = "spada"
	var t := g.create_tween().set_parallel()
	var czas := 0.02 if Stan.szybko else 0.65
	t.tween_property(wolski, "position:x", -1.7, czas)
	t.tween_property(wolski, "position:y", 1.78, czas).set_ease(Tween.EASE_IN).set_trans(Tween.TRANS_QUAD)
	t.tween_property(wolski, "przechyl", 1.4, czas)
	await t.finished
	wolski.przechyl = 0.0
	wolski.poza = "lezy"
	wolski.ustaw(Vector3(-1.35, 1.84, -2.8), 1.4)
	Dzwiek.graj("lomot")
	halski.poza = "stoi"
	await Stan.czekaj(0.8)
	g.ciemno = false
	await Stan.czekaj(1.2)
	await rozmowa("final.o4")
	await rozmowa("final.o5")
	if wera:
		wera.ustaw(Vector3(2.9, 3.4, -3.0), -1.6)
		await rozmowa("final.o6")
