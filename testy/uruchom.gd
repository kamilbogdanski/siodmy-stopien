extends Node
## Uruchamia skrypt podany po „--” wewnątrz gry, żeby miał dostęp do Stan, Dzwiek, Lektor i Obraz.
## Przykład: godot --headless --path . testy/uruchom.tscn -- testy/przejscie.gd swiadek

func _ready() -> void:
	var p := OS.get_cmdline_user_args()[0]
	add_child(load(p if p.is_absolute_path() else "res://" + p).new())
