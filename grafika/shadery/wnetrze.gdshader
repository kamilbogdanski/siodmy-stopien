shader_type spatial;
// Wyrenderowane tło nałożone na prostą bryłę wnętrza.
// Tło ma już wypieczone światło, więc prawdziwe lampy służą tu do cieni postaci:
// liczymy, jaka część światła dociera do punktu, i o tyle przyciemniamy obraz.
// Latarka świeci osobno, na czystym kolorze ścian i mebli.
render_mode cull_disabled, ambient_light_disabled, fog_disabled;
#include "swiatlo.gdshaderinc"

uniform sampler2D tlo : source_color, filter_linear_mipmap;
uniform sampler2D kolor : source_color, filter_linear_mipmap;
uniform sampler2D energia : filter_linear_mipmap, hint_default_black; // patrz swiatlo.gdshaderinc
uniform sampler2D normalne : filter_linear_mipmap; // kierunki powierzchni z renderu, dla latarki
uniform bool ma_normalne = false;
uniform float jasnosc = 1.0;
uniform float sila_cienia : hint_range(0.0, 3.0) = 1.25;
uniform float sila_latarki = 1.0;
// W przeglądarce (renderer Compatibility) cienie postaci liczymy tutaj, z kapsuł rozpiętych na kościach.
uniform bool proste = false;
uniform int ile_kapsul = 0;
uniform vec4 kapsuly_a[16]; // xyz początek, w promień
uniform vec4 kapsuly_b[16];
uniform int ile = 0;
uniform vec4 lampy[8];
uniform vec3 barwy[8];

varying vec3 punkt;
varying vec3 udzial;
varying vec3 farba;
varying vec3 rzezba;

float kat_padania(vec3 n, vec3 l) {
	return 0.35 + 0.65 * abs(dot(n, l));
}

// Ile światła z lampy dociera do punktu p obok kapsuł.
float widac(vec3 p, vec3 lampa) {
	float w = 1.0;
	vec3 d1 = lampa - p;
	float a = dot(d1, d1);
	for (int i = 0; i < ile_kapsul; i++) {
		if (i % 4 == 0) { // cztery kapsuły to jedna postać, więc daleką postać pomijamy w całości
			vec3 m = kapsuly_a[i + 2].xyz - p;
			float u = clamp(dot(m, d1) / a, 0.0, 1.0);
			vec3 z = m - d1 * u;
			if (dot(z, z) > 1.9) {
				i += 3;
				continue;
			}
		}
		vec3 q = kapsuly_a[i].xyz;
		vec3 d2 = kapsuly_b[i].xyz - q;
		vec3 r = p - q;
		float e = max(dot(d2, d2), 0.0001);
		float f = dot(d2, r);
		float c = dot(d1, r);
		float b = dot(d1, d2);
		float m = max(a * e - b * b, 0.00001);
		float s = clamp((b * f - c * e) / m, 0.0, 1.0);
		float t = clamp((b * s + f) / e, 0.0, 1.0);
		s = clamp((b * t - c) / a, 0.0, 1.0);
		float o = length(p + d1 * s - q - d2 * t);
		float prom = kapsuly_a[i].w;
		float mgla = 0.03 + 0.16 * s; // im dalej od postaci, tym bardziej miękki brzeg
		w *= smoothstep(prom - mgla, prom + mgla, o);
	}
	return w;
}

void vertex() {
	punkt = (MODEL_MATRIX * vec4(VERTEX, 1.0)).xyz;
}

void fragment() {
	vec3 b = texture(tlo, UV).rgb * jasnosc;
	vec3 jasne = rozswietl(b, texture(energia, UV).r * jasnosc) - b;
	vec3 n = normalize(cross(dFdx(punkt), dFdy(punkt)));
	vec3 s = vec3(0.0);
	vec3 dociera = vec3(0.0);
	for (int i = 0; i < ile; i++) {
		vec3 d = lampy[i].xyz - punkt;
		float r = length(d);
		float z = r / lampy[i].w;
		z *= z;
		z = max(1.0 - z * z, 0.0);
		vec3 u = barwy[i] * (z * z / max(r * r, 0.0001) * kat_padania(n, d / r));
		s += u;
		if (proste && ile_kapsul > 0 && r < lampy[i].w && dot(u, vec3(1.0)) > 0.004) {
			dociera += u * widac(punkt + n * 0.01, lampy[i].xyz);
		} else {
			dociera += u;
		}
	}
	float c = sila_cienia;
	farba = texture(kolor, UV).rgb;
	// szyby, neony i ekrany są jaśniejsze od własnego koloru, bo same świecą, więc cień ich nie gasi
	c *= 1.0 - smoothstep(0.7, 1.3, dot(b, vec3(0.333)) / (dot(farba, vec3(0.333)) + 0.02));
	udzial = b * c / max(s, vec3(0.00001));
	ALBEDO = vec3(1.0);
	EMISSION = (proste ? max(b * (1.0 - c) + udzial * dociera, vec3(0.0)) : b * (1.0 - c)) + jasne;
	ROUGHNESS = 1.0;
	SPECULAR = 0.0;
	NORMAL = normalize((VIEW_MATRIX * vec4(n, 0.0)).xyz);
	vec3 r = texture(normalne, UV).rgb * 2.0 - 1.0;
	rzezba = ma_normalne && dot(r, r) > 0.2 ? normalize((VIEW_MATRIX * vec4(normalize(r), 0.0)).xyz) : NORMAL * (dot(NORMAL, VIEW) < 0.0 ? -1.0 : 1.0);
}

void light() {
	if (SPECULAR_AMOUNT < 0.01) { // latarka ma wyłączony połysk i po tym ją poznajemy
		float p = max(dot(rzezba, LIGHT), 0.0);
		DIFFUSE_LIGHT += farba * LIGHT_COLOR * ATTENUATION * sila_latarki * (0.22 + 0.85 * p);
		DIFFUSE_LIGHT += LIGHT_COLOR * ATTENUATION * sila_latarki * 0.09 * pow(max(dot(rzezba, normalize(LIGHT + VIEW)), 0.0), 40.0);
	} else {
		DIFFUSE_LIGHT += udzial * LIGHT_COLOR * ATTENUATION * kat_padania(NORMAL, LIGHT) / PI;
	}
}
