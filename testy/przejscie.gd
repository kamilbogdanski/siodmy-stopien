extends Node
## Bot przechodzi całą grę do wybranego zakończenia: testy/przejscie.gd <zakończenie> [nowe] [lektor]
## „nowe”: po drodze zbiera wszystko w czterech dodatkowych miejscach. „lektor”: sprawdza też nagrania.
var g; var ui; var plan := []; var ze := []; var dow := ""; var nn := 0; var stop := false; var zly := false; var kwestie := {}
const EV := ["Wolski dzwoni", "Halski wchodzi", "Gaśnie światło", "Wolski spada", "Nadia dzwoni", "Skan na"]
func klik() -> void:
	if g.has_meta("koniec"): return
	if ui._otwarty and ui._otwarty.has_meta("zamknij") and ui._wybrano.get_connections().size() > 0:
		var t := ""
		for l in ui._otwarty.find_children("*", "Label", true, false):
			t = l.text; break
		var w := "akta" if zly else "raport"
		if t.begins_with("Jak"): w = "domofon"
		elif t.begins_with("Co mnie"): w = "spinka"
		elif not t.begins_with("Dlaczego"): w = dow
		for b in ui._otwarty.find_children("*", "Button", true, false):
			if b.has_meta("klucz") and b.get_meta("klucz") == w: b.pressed.emit(); return
		for b in ui._otwarty.find_children("*", "Button", true, false):
			for l in b.find_children("*", "Label", true, false):
				if w != "" and l.text == Dowody.LISTA[w][0]: b.pressed.emit(); return
		ui._otwarty.get_meta("zamknij").call(); return
	var o: Array = ui.guziki.duplicate()
	if o.is_empty(): return
	if o.size() == 1: o[0].pressed.emit(); return
	for q in plan:
		for b in o:
			if q in b.text: b.pressed.emit(); return
	if o[0].text == "Dopytaj":
		for m in ze:
			if m[0] in ui._tekst.text: dow = m[1]; ze.erase(m); o[1].pressed.emit(); return
		nn += 1
		if ze.is_empty() or nn > 9: o[2].pressed.emit()
		else: o[3].pressed.emit()
		return
	for e in EV:
		for b in o:
			if b.text.begins_with(e): b.pressed.emit(); return
	o[0].pressed.emit()
func spokoj() -> void:
	var t := 0
	while true:
		await get_tree().process_frame
		if g.has_meta("koniec"): return
		if g.zajety == 0 and g._droga.is_empty(): 
			t += 1
			if t > 4: return
		else: t = 0
		klik()
func idz(id: String) -> void:
	await spokoj()
	for c in g.cele:
		if c.id == id:
			if c.ukryty and not c.odkryty:
				g.bohater.position = c.stan_przy if c.stan_przy.y > 0.05 or true else c.stan_przy
				g.swiatlo_wlaczone = true
				var d = c.miejsce - g.bohater.position; g.bohater.patrz_na(c.miejsce)
				for i in 90:
					g.bohater.patrz_na(c.miejsce); await get_tree().process_frame
					if c.odkryty: break
				if not c.odkryty: printerr("NIE ODKRYTO ", id, " ", d, " kąt ", g.bohater.kat); c.odkryty = true
				g.swiatlo_wlaczone = false
			nn = 0; g.uzyj(c)
			if id == "sam":  # samochód otwiera listę miejsc
				var b: Node = null
				while b == null:
					await get_tree().process_frame
					if is_instance_valid(ui._otwarty): b = ui._otwarty.find_child("biuro", true, false)
				if ui._otwarty.find_child("bar", true, false): printerr("BAR NA LIŚCIE SAMOCHODU")
				b.pressed.emit()
			await spokoj(); return
	printerr("BRAK ", id, " w ", Stan.pokoj, " ", g.cele.map(func(c): return c.id))
func lacz(a: String, b: String) -> void:
	await spokoj(); ui.tablica(); await get_tree().process_frame; ui._zaznacz(a); ui._zaznacz(b); var e = ui._otwarty; ui._polacz()
	for i in 4: await get_tree().process_frame
	if ui._otwarty == e and is_instance_valid(e): ui.zamknij_ekran()
	await spokoj()
	var ok := false
	for w in Wnioski.LISTA:
		if w.z.has(a) and w.z.has(b) and Stan.wiem(w.id): ok = true
	if not ok: printerr("BRAK WNIOSKU ", a, "+", b)
func nowe() -> void:
	await p("komisariat")
	for h in ["dep", "dyz", "tel", "lis", "zeg", "zdj", "cel", "law"]: await idz(h)
	ze = [["To stary dom", "bezpiecznik"], ["Pojechaliśmy od razu", "dyzur"]]; await idz("osoba_kania"); await idz("dep"); await p("sadowa")
	for h in ["mia", "wal", "lus", "sto", "biu", "not", "row", "loz", "rys", "okn"]: await idz(h)
	await p("willa"); plan = ["1206"]
	for h in ["por", "slu", "sej", "sej", "toa", "for", "tel", "tel", "sto", "okn"]: await idz(h)
	plan = ["świadka"]; await p("cmentarz")
	for h in ["gro", "gro", "lil", "zni", "kap", "law", "sas", "osoba_kania"]: await idz(h)
	plan = []; await p("komisariat"); await idz("osoba_kania")
	for q in [["akta", "dyzur"], ["dyzur", "czek"], ["bilety", "liscik"], ["rekawiczka", "prawa"], ["lilie", "udzialy"], ["znicz", "zgloszenie"], ["notes", "umowa"]]: await lacz(q[0], q[1])
	await p("schody")
func p(id: String) -> void:
	await spokoj(); g.idz_do(id); await spokoj()
func _ready() -> void:
	var cel: String = OS.get_cmdline_user_args()[1]; zly = cel == "nazwisko"
	Stan.bez_zapisu = true; Stan.szybko = true; g = load("res://silnik/gra.tscn").instantiate(); add_child(g); ui = g.ui; Lektor.wlaczony = OS.get_cmdline_user_args().has("lektor"); Obraz.pilnuj = false
	Engine.time_scale = 4.0
	get_tree().create_timer(6000.0).timeout.connect(func(): printerr("ZA DŁUGO ", Stan.pokoj, " zajety ", g.zajety, " guziki ", ui.guziki.map(func(b): return b.text), " tekst ", ui._tekst.text); get_tree().quit())
	g.zacznij(true); await get_tree().create_timer(0.5).timeout
	for h in ["sek", "akta", "foto", "szu", "okno", "kan", "tv"]: await idz(h)
	await lacz("akta", "foto"); await idz("wyj"); await get_tree().create_timer(0.5).timeout
	for h in ["aut", "dom", "pla", "wit", "bra", "gra"]: await idz(h)
	await lacz("automat", "domofon"); await idz("bar")
	for h in ["sza", "men", "pla1", "osoba_lena", "sto"]: await idz(h)
	ze = [["było pusto", "foto"], ["nie znałem", "automat"]]; await idz("osoba_bruno"); await idz("wyj"); await idz("bra"); await get_tree().create_timer(0.5).timeout
	for h in ["bez", "kre", "por", "spi", "win", "rek"]: await idz(h)
	await lacz("akta", "bezpiecznik"); await lacz("bezpiecznik", "rekawiczka"); await idz("d14")
	for h in ["kap", "fot", "mag", "okn", "kre"]: await idz(h)
	ze = [["spałam", "kapelusz"], ["Światło zgasło", "bezpiecznik"]]; await idz("osoba_nadia"); await idz("kre")
	plan = ["kto zepchnął"]; await idz("osoba_marek"); plan = []
	await lacz("kroki", "porecz"); await lacz("szuflada", "kapelusz"); await idz("wyj"); await idz("wyj"); await idz("sam"); await idz("osoba_lena")
	await p("bar"); await idz("osoba_wera"); await idz("osoba_bruno"); await idz("osoba_wera"); await lacz("rachunek", "liscik"); await lacz("sekretarka", "karta")
	await p("lab")
	for h in ["ter", "reg", "fot", "jub", "ser", "biu", "tub"]: await idz(h)
	await lacz("liscik", "udzialy"); await lacz("spinka", "fotografia"); await lacz("raport", "automat"); await lacz("umowa", "zgloszenie"); await lacz("kapelusz", "echo")
	await get_tree().create_timer(0.5).timeout; await p("biuro"); ze = [["Przyjechałem", "domofon"], ["zmarł na miejscu", "zgloszenie"]]; await p("lab"); await idz("osoba_halski")
	await p("m14"); await idz("osoba_nadia"); await p("bar"); await idz("osoba_wera"); ze = [["byłam w domu", "rekawiczka"], ["umówiona", "liscik"]]; await idz("osoba_wera"); await idz("osoba_wera"); await idz("osoba_bruno")
	await p("m14"); await idz("mag"); await lacz("tasma", "raport"); await p("biuro"); await idz("osoba_lena"); await idz("osoba_lena"); await p("schody")
	if OS.get_cmdline_user_args().has("nowe"): await nowe()
	print("stan ", Stan.dowody.size(), "/", Dowody.LISTA.size(), " ", Stan.wnioski.size(), "/", Wnioski.LISTA.size(), " wera ", Stan.fakt("weraWyzn"), " halski ", Stan.fakt("halDone"))
	plan = {wypadek = ["To był wypadek", "odchodzę"], umowa = ["To był wypadek", "biorę jego"], kobieta = ["Nadia Morawska jest"], maszyna = ["Zrobił to Marek"], nazwisko = ["Halski go"], wolski = ["Halski go", "prokuratorowi"], lena = ["Halski go", "tylko Lenie"], swiadek = ["Halski go", "Zeznawać"], wera = ["Halski go", "Przemilcz", "propozycję Wery"], zona = ["Wera Halska"]}[cel]
	await idz("kre")
	while not g.has_meta("koniec"): await get_tree().process_frame; klik()
	var k = g.get_meta("koniec"); print("OK " if k == cel else "ZLE ", cel, " ", k, " ", Time.get_ticks_msec() / 1000, "s"); 
	if Lektor.wlaczony: print("bez nagrania: ", Lektor.brakuje.size(), " ", Lektor.brakuje.slice(0, 12))
	get_tree().quit()
