extends Node
## Porównuje teksty z nagraniami: wypisuje kwestie bez nagrania i nagrania, których nic już nie używa.
## godot --headless --path . testy/uruchom.tscn -- testy/teksty.gd

func _ready() -> void:
	var g: Gra = load("res://silnik/gra.tscn").instantiate()
	Stan.bez_zapisu = true
	add_child(g)
	var kwestie := {}
	var dodaj := func(kto: String, t: String) -> void:
		t = t.strip_edges()
		if t != "":
			kwestie[Lektor.skrot(kto, t)] = "%s: %s" % [kto, t]
	for w in _wszystkie("res://fabula", ".txt"):
		for l in FileAccess.get_file_as_string(w).split("\n"):
			if l.length() < 3 or l[1] != ":" or not Lektor.GLOS.has(l[0]):
				continue
			for v: String in _warianty(l.substr(2)):
				dodaj.call(l[0], v)
	for d in Dowody.LISTA:
		dodaj.call("I", Dowody.LISTA[d][0])
	for z in Zakonczenia.LISTA:
		dodaj.call("I", Zakonczenia.LISTA[z][0])
	var brak := kwestie.keys().filter(func(k): return not ResourceLoader.exists("res://dzwiek/glosy/%s.mp3" % k))
	for k in brak:
		print("BRAK NAGRANIA  ", kwestie[k])
	print("Kwestii w plikach .txt: ", kwestie.size(), ", bez nagrania: ", brak.size())
	get_tree().quit()


func _wszystkie(gdzie: String, koncowka: String) -> Array:
	var w := []
	for d in DirAccess.get_directories_at(gdzie):
		w.append_array(_wszystkie(gdzie + "/" + d, koncowka))
	for f in DirAccess.get_files_at(gdzie):
		if f.ends_with(koncowka):
			w.append(gdzie + "/" + f)
	return w


## Rozwija {warunek|tak|nie} na wszystkie możliwe teksty.
func _warianty(t: String) -> Array:
	var a := t.rfind("{")
	if a < 0:
		return [t]
	var b := t.find("}", a)
	var cz := t.substr(a + 1, b - a - 1).split("|")
	var w := []
	for i in range(1, maxi(3, cz.size())):
		w.append_array(_warianty(t.substr(0, a) + (cz[i] if i < cz.size() else "") + t.substr(b + 1)))
	return w
