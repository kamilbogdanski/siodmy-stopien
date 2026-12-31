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
uniform bool twarz = false;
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

void fragment() {
	vec2 v = vec2(UV.x, 1.0 - UV.y);
	vec2 u = kadr.xy + (UV - 0.5) * kadr.zw / zblizenie;
	float d = 0.5;
	vec2 q = u;
	for (int i = 0; i < 7; i++) {
		d = twarz ? textureLod(a, q, 0.0).a : textureLod(z, q, 0.0).r;
		q = u - (par + (u - kadr.xy) * (zblizenie - 1.0) * 0.13) * (d - 0.35);
	}
	q = clamp(q, 0.002, 0.998);
	vec4 A = textureLod(a, q, 0.0);
	vec4 B = textureLod(b, q, 0.0);
	vec3 o;
	if (twarz) {
		vec2 w = u + par * 0.4;
		float sl = smoothstep(-0.35, 0.55, sin(w.y * 62.0 + w.x * 2.0));
		vec3 bg = mix(vec3(0.05, 0.20, 0.24), vec3(0.30, 0.05, 0.14), smoothstep(0.55, 0.95, w.x)) * sl
				* smoothstep(0.36, 0.62, w.x) * smoothstep(1.05, 0.8, w.x) * smoothstep(0.05, 0.3, w.y) * smoothstep(0.98, 0.6, w.y) * 0.85
				+ vec3(0.010, 0.014, 0.018);
		vec4 m = mix(A, B, mx);
		o = mix(bg, m.rgb, m.a);
	} else {
		o = mix(A.rgb, B.rgb, mx);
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
