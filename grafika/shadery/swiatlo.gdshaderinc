// Zakres HDR tła. „energia” to osobna mapa z renderu: ile razy jaśniejsza od obrazu była naprawdę lampa, neon albo ekran.
// Na zwykłym ekranie światła dochodzą najwyżej do czystej bieli, na ekranie HDR świecą tak mocno, jak pozwala zapas.
global uniform float zapas;

// Uwaga: nazwy zmiennych nie mogą się tu powtarzać z uniformami shaderów, które włączają ten plik.
vec3 rozswietl(vec3 b, float moc) {
	float mx = max(b.r, max(b.g, b.b));
	float sufit = mix(1.0, zapas, 0.8) / max(mx, 0.02);
	float wzrost = exp2(moc * 4.0) - 1.0;
	float miejsce = max(sufit - 1.0, 0.0001);
	return b * (1.0 + miejsce * (1.0 - exp(-wzrost / miejsce)));
}
