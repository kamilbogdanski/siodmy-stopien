extends Czolowka
## Film otwierający: lista ujęć i napisów. Każde ujęcie to zwykła funkcja z „await”.
## Kamerę opisuje funkcja (s: sekundy, p: postęp 0..1, e: wygładzony postęp): zoom, x i y to kadr, dx i dy to ruch w głąb,
## k jasność, mx przejście do drugiego obrazu, deszcz, blysk. Na ekranie widać ok. 82% wysokości obrazu, resztę zakrywają pasy.

## Kto mówi w cudzysłowach. Resztę czyta detektyw.
const MOWIA := {"„Mam dowody. Będę na górze za dwadzieścia minut.”": "G", "„Niech pan przyjdzie sam.”": "G", "„Spóźnił się pan.”": "H", "„Halo? Niech ktoś zapali światło.”": "T",
	 "„Napisali, że spadł. Proszę sprawdzić, czy na pewno.”": "K"}


func _kto_mowi(t: String) -> String:
	return MOWIA.get(t, "-")


func _ujecia() -> Array[Callable]:
	return [_miasto, _tuby, _data, _budka, _klatka, _upadek, _kreda, _dzis, _biuro, _twarz]


func _zgas(sekundy: float) -> void:
	_schowaj()
	await _cz(sekundy)


func _miasto() -> void:
	_pokaz("miasto", 14.4, func(s, _p, e): return {zoom = 1.03 + 0.18 * e, x = -0.06 * e, y = 0.01 - 0.045 * e, dx = -0.02 + 0.05 * e, deszcz = 0.9, k = _wej(s, 1.6) * _wej(14.2 - s, 0.6) * _lampa(s)})
	await _cz(1.5)
	await _powiedz("W tym mieście nikt nie musi umierać na dobre.")
	await _cz(3.6)
	await _zgas(0.35)
	await _powiedz("Tak przynajmniej piszą na plakatach.")
	await _cz(2.9)
	await _zgas(0.35)
	await _powiedz("Trzeba tylko mieć na to pieniądze.")
	await _cz(2.8)
	await _zgas(0.5)


func _tuby() -> void:
	_pokaz("tuby", 18.6, func(s, _p, e): return {zoom = 1.02 + 0.24 * e, x = -0.004 * e, y = -0.01 * e, dx = 0.024 - 0.05 * e, k = _wej(s, 1.0) * _wej(18.4 - s, 0.6) * (1.0 - 0.05 * maxf(0.0, sin(s * 1.7)))})
	_d("film_tuby")
	await _cz(1.1)
	await _powiedz("Firma Pamięć robi kopie zmarłych. Ludzie mówią na nie echa.")
	await _cz(4.3)
	await _zgas(0.3)
	await _powiedz("Echo ma twarz, głos i wspomnienia tego, kto umarł.")
	await _cz(3.9)
	await _zgas(0.3)
	await _powiedz("Ale według prawa nie jest człowiekiem. Nikt nie musi go słuchać.")
	await _cz(4.6)
	_schowaj()
	await _cz(0.7)


func _data() -> void:
	_czern()
	_d("grzmot")
	await _cz(0.5)
	await _powiedz("17 stycznia, siedem lat temu", "duzy")
	await _cz(2.5)
	_schowaj()
	await _cz(0.5)


func _budka() -> void:
	_pokaz("budka", 8.6, func(s, _p, e): return {zoom = 1.04 + 0.24 * e, x = 0.045 * e, y = -0.05 * e, dx = -0.022 + 0.05 * e, deszcz = 1.0, k = _wej(s, 0.9) * _wej(8.6 - s, 0.5) * _lampa(s), blysk = 0.9 * _bl(s - 6.4)})
	_d("wybieranie")
	await _cz(1.4)
	await _powiedz("„Mam dowody. Będę na górze za dwadzieścia minut.”")
	await _cz(3.1)
	await _powiedz("„Niech pan przyjdzie sam.”")
	await _cz(1.5)
	_d("grzmot")
	await _cz(1.7)
	_schowaj()


func _klatka() -> void:
	_pokaz("klatka", 9.6, func(s, _p, e): return {zoom = 1.06 + 0.16 * e, x = 0.05 * e, y = -0.05 * e, dx = 0.03 - 0.06 * e, mx = 1.0 if s > 5.4 else 0.8 if s > 5.1 and s < 5.22 else 0.0, k = _wej(s, 0.6) * _wej(9.2 - s, 0.25)})
	for i in 5:
		_d("krok_%d" % (i % 3 + 1))
		await _cz(0.25 if i == 3 else 0.62)
		if i == 3:
			_d("skrzypniecie")
	await _powiedz("„Spóźnił się pan.”")
	await _cz(1.7)
	_d("prad")
	_schowaj()
	await _cz(0.9)
	await _powiedz("„Halo? Niech ktoś zapali światło.”")
	await _cz(2.2)
	_schowaj()
	await _cz(0.3)


func _upadek() -> void:
	_czern()
	_d("skrzypniecie")
	await _cz(0.42)
	_d("lomot")
	await _cz(1.7)


func _kreda() -> void:
	_pokaz("kreda", 13.6, func(s, _p, e): return {zoom = 1.38 - 0.34 * e, y = 0.05 - 0.05 * e, dy = 0.02 - 0.04 * e, k = 0.9 * _wej(s, 0.08) * _wej(13.4 - s, 0.5), blysk = 1.3 * _bl(s) + 0.9 * _bl(s - 4.6) + 0.9 * _bl(s - 9.0)})
	_d("migawka")
	_d("film_sprawa")
	await _cz(0.7)
	await _powiedz("Sprawa numer 114. Upadek ze schodów, awaria światła.", "maszyna")
	await _cz(3.5)
	_d("migawka")
	await _cz(0.2)
	await _powiedz("Nazwisko ofiary ktoś zamalował tuszem.", "maszyna")
	await _cz(3.4)
	await _zgas(0.25)
	_d("migawka")
	await _powiedz("Świadków nie było. Sprawę zamknięto.", "maszyna")
	await _cz(3.4)
	_schowaj()
	await _cz(0.5)


func _dzis() -> void:
	_czern()
	await _cz(0.2)
	await _powiedz("Dziś", "duzy")
	await _cz(1.5)
	_schowaj()
	await _cz(0.4)


func _biuro() -> void:
	_pokaz("biuro", 17.4, func(s, _p, e): return {zoom = 1.02 + 0.24 * e, y = -0.06 * e, dx = -0.03 + 0.06 * e, k = _wej(s, 1.1) * _wej(17.2 - s, 0.5) * _lampa(s)})
	_d("film_dzis")
	await _cz(1.0)
	await _powiedz("Jestem prywatnym detektywem. Szukam odpowiedzi, za które ktoś zapłaci.")
	await _cz(4.3)
	await _zgas(0.3)
	await _powiedz("Przez siedem lat o sprawę 114 nie zapytał nikt.")
	await _cz(3.3)
	_schowaj()
	_d("telefon")
	await _cz(1.3)
	_d("telefon")
	await _cz(0.5)
	await _powiedz("„Napisali, że spadł. Proszę sprawdzić, czy na pewno.”")
	await _cz(3.7)
	_schowaj()
	await _cz(0.5)


func _twarz() -> void:
	_pokaz("twarz", 10.5, func(s, _p, e): return {zoom = 1.07 - 0.06 * e, dx = 0.02 - 0.03 * e, mx = 0.0 if s < 1.5 else clampf((s - 1.5) * 5.0, 0.0, 1.0) * (0.9 + 0.1 * sin(s * 23.0) * sin(s * 7.0)), k = _wej(s, 0.8)})
	await _cz(1.35)
	_d("zapalniczka")
	await _cz(1.1)
	for l in _litery:
		l.modulate.a = 0.0
	_logo.visible = not pominiete
	_litery[0].modulate.a = 1.0
	for i in 7:
		await _cz(0.52 if i == 6 else 0.21)
		if pominiete:
			return
		_litery[i + 1].modulate.a = 1.0
		if i < 6:
			_d("krok_%d" % (i % 3 + 1))
		else:
			# siódmy stopień skrzypi, a jego światło zapala się jak stary neon
			_d("skrzypniecie")
			var t := create_tween()
			for q in [0.12, 1.0, 0.2, 1.0, 0.35, 1.0]:
				t.tween_property(_litery[7], "modulate:a", q, 0.02)
				t.tween_interval(0.09)
			await _cz(0.24)
			_d("akord")
	await _cz(4.2)


