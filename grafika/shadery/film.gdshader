shader_type canvas_item;
#include "przestrzen.gdshaderinc"
// Ujęcie czołówki: obraz z mapą głębi, przez co kamera naprawdę mija bliższe rzeczy.
uniform sampler2D a : filter_linear;
uniform sampler2D b : filter_linear;
uniform sampler2D z : filter_linear;
uniform vec4 kadr = vec4(0.5, 0.5, 1.0, 1.0);
uniform vec2 par = vec2(0.0);
uniform float czas = 0.0;
uniform float mx = 0.0;
uniform float k = 0.0;
uniform float deszcz = 0.0;
uniform vec4 dym = vec4(0.0);      // skąd leci (x, y), siła, rozchodzenie się na boki
uniform float oddech = 0.0;        // bliższe postacie lekko się unoszą
uniform float babelki = 0.0;       // tuby: bąbelki i kołysanie ciał
uniform float pyl = 0.0;           // drobiny w świetle
uniform float zblizenie = 1.0;
uniform float asp = 1.777;
uniform float blysk = 0.0;

float h(vec2 p) {
	return fract(sin(dot(p, vec2(41.3, 289.1))) * 43758.5453);
}

float rn(vec2 u, float s, float sp, float w) {
	u.x += u.y * 0.09;
	vec2 q = vec2(u.x * s, u.y * s * 0.055 + czas * sp);
	float cx = floor(q.x);
	q.y += h(vec2(cx, 3.0)) * 37.0;
	float cy = floor(q.y);
	if (h(vec2(cx, cy)) < 0.55) {
		return 0.0;
	}
	vec2 f = vec2(fract(q.x), fract(q.y));
	return smoothstep(w, 0.0, abs(f.x - 0.2 - 0.6 * h(vec2(cx, cy + 9.0)))) * smoothstep(0.0, 0.2, f.y) * smoothstep(0.75, 0.2, f.y);
}

float sz(vec2 p) {
	vec2 i = floor(p);
	vec2 f = fract(p);
	f = f * f * (3.0 - 2.0 * f);
	return mix(mix(h(i), h(i + vec2(1.0, 0.0)), f.x), mix(h(i + vec2(0.0, 1.0)), h(i + vec2(1.0, 1.0)), f.x), f.y);
}

float fb(vec2 p) {
	return sz(p) * 0.5 + sz(p * 2.1 + 7.0) * 0.3 + sz(p * 4.3 + 3.0) * 0.2;
}

float tuba(vec2 q, float x) {
	return smoothstep(0.072, 0.05, abs(q.x - x)) * smoothstep(0.355, 0.42, q.y) * smoothstep(0.765, 0.70, q.y);
}

float kula(vec2 p, float s) {
	vec2 c = floor(p);
	vec2 f = fract(p) - 0.5 - 0.3 * (vec2(h(c + s), h(c + s + 5.0)) - 0.5);
	float r = 0.05 + 0.11 * h(c + s + 9.0);
	if (h(c + s + 2.0) < 0.55) {
		return 0.0;
	}
	return smoothstep(0.05, 0.0, abs(length(f) - r)) * 0.7 + smoothstep(0.06, 0.0, length(f + r * 0.4));
}

void fragment() {
	vec2 v = vec2(UV.x, 1.0 - UV.y);
	vec2 u = kadr.xy + (UV - 0.5) * kadr.zw / zblizenie;
	float d = 0.5;
	vec2 q = u;
	for (int i = 0; i < 7; i++) {
		d = textureLod(z, q, 0.0).r;
		q = u - (par + (u - kadr.xy) * (zblizenie - 1.0) * 0.13) * (d - 0.35);
	}
	float postac = smoothstep(0.45, 0.8, d) * oddech;
	q += vec2(0.0007 * sin(czas * 0.5), 0.0021 * sin(czas * 1.45)) * postac;
	float w_tubie = 0.0;
	if (babelki > 0.0) {
		for (int i = 0; i < 3; i++) {
			float fi = float(i);
			float m = tuba(q, 0.287 + 0.2133 * fi);
			w_tubie += m;
			q += vec2(0.0034 * sin(czas * 0.55 + fi * 2.1 + q.y * 4.0), 0.0042 * sin(czas * 0.42 + fi * 1.7)) * m * babelki;
		}
	}
	q = clamp(q, 0.002, 0.998);
	vec3 o = mix(textureLod(a, q, 0.0).rgb, textureLod(b, q, 0.0).rgb, mx);
	if (w_tubie > 0.0) {
		vec2 g = vec2(q.x * 1.777 + 0.004 * sin(q.y * 40.0 + czas), q.y);
		float s = kula(g * 26.0 + vec2(0.0, czas * 1.9), 1.0) * 0.5 + kula(g * 44.0 + vec2(3.0, czas * 2.6), 4.0) * 0.35;
		o += s * w_tubie * babelki * vec3(0.30, 0.62, 0.70) * (0.25 + o);
	}
	if (dym.z > 0.0) {
		vec2 r = (q - dym.xy) * vec2(1.777, 1.0);
		float wys = -r.y;
		float sr = (sz(vec2(wys * 5.0 - czas * 0.45, 1.0)) - 0.5) * max(wys, 0.0) * 1.1;
		float sze = 0.006 + max(wys, 0.0) * dym.w;
		float m = exp(-pow((r.x - sr) / sze, 2.0)) * smoothstep(0.0, 0.02, wys) * smoothstep(0.62, 0.08, wys);
		float n = 1.0 - abs(2.0 * fb(vec2(r.x * 11.0 + wys * 2.0, wys * 6.0 - czas * 0.38)) - 1.0);
		o = mix(o, vec3(0.40, 0.50, 0.54), m * n * n * n * dym.z * 0.75);
	}
	if (pyl > 0.0) {
		vec2 g = q * vec2(1.777, 1.0) * 17.0 + vec2(czas * 0.11 + 0.3 * sin(czas * 0.3), czas * 0.07);
		vec2 c = floor(g);
		vec2 f = fract(g) - 0.2 - 0.6 * vec2(h(c), h(c + 4.0));
		float s = smoothstep(0.055, 0.0, length(f)) * step(0.5, h(c + 8.0)) * (0.5 + 0.5 * sin(czas * 0.9 + 40.0 * h(c + 2.0)));
		o += s * pyl * (o * 1.6 + 0.03);
	}
	o *= k;
	if (deszcz > 0.0) {
		vec2 r = vec2(v.x * asp, UV.y);
		float s = rn(r, 46.0, -2.6, 0.10) * 0.5 + rn(r + 3.1, 85.0, -2.0, 0.12) * 0.3 + rn(r + 7.7, 21.0, -3.4, 0.05) * 0.45;
		o += s * deszcz * (vec3(0.10, 0.13, 0.15) + o * 0.7);
	}
	o += blysk * vec3(0.35, 0.42, 0.5) * (o + 0.06);
	o *= 1.0 - smoothstep(0.38, 0.85, length((v - 0.5) * vec2(1.05, 1.15))) * 0.75;
	o = z_srgb(o);
	float jas = max(o.r, max(o.g, o.b));
	if (liniowo && zapas > 1.0) { // lampy i neony na ekranie HDR
		o *= 1.0 + (zapas - 1.0) * 0.6 * smoothstep(0.45, 1.0, jas);
	}
	COLOR = vec4(o, 1.0);
}
