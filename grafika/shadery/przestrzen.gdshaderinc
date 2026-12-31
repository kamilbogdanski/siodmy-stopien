// Gdy ekran pokazuje HDR, Godot liczy obraz 2D w świetle liniowym. Te funkcje pilnują, żeby kolory
// wyszły takie same jak na zwykłym ekranie. „zapas” mówi, ile razy jaśniej od bieli umie świecić ekran (1.0 bez HDR).
global uniform bool liniowo;
global uniform float zapas;

vec3 na_srgb(vec3 c) {
	c = max(c, vec3(0.0));
	return liniowo ? mix(1.055 * pow(c, vec3(1.0 / 2.4)) - 0.055, c * 12.92, vec3(lessThan(c, vec3(0.0031308)))) : c;
}

vec3 z_srgb(vec3 c) {
	c = max(c, vec3(0.0));
	return liniowo ? mix(pow((c + 0.055) / 1.055, vec3(2.4)), c / 12.92, vec3(lessThan(c, vec3(0.04045)))) : c;
}

// krycie ciemnej nakładki
float kryj(float a) {
	return liniowo ? 1.0 - pow(1.0 - clamp(a, 0.0, 1.0), 2.2) : a;
}
