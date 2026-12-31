extends Node
## Uruchamia wbudowany test płynności bez klikania w menu i wypisuje wynik:
## godot --path . testy/uruchom.tscn -- testy/plynnosc.gd --test-plynnosci

func _ready() -> void:
	var g: Gra = load("res://silnik/gra.tscn").instantiate()
	add_child(g)
	await get_tree().process_frame
	g.add_child(load("res://silnik/test_plynnosci.gd").new())
