shader_type canvas_item;
// Ruchoma twarz w rozmowie: zdjęcie, na nim ułożenia ust i powiek z arkusza mimika.webp, a do tego oddech i drobny ruch głowy.
#include "przestrzen.gdshaderinc"
uniform sampler2D mimika : filter_linear;
uniform sampler2D glebia : filter_linear;
uniform vec4 usta = vec4(0.0);
uniform vec4 oczy = vec4(0.0);
uniform vec3 ust = vec3(0.0);
uniform vec3 oko = vec3(0.0);
uniform vec2 obrot = vec2(0.0);
uniform vec2 skret = vec2(0.0);
uniform vec2 szyja = vec2(0.5, 0.7);
uniform float oddech = 0.0;
uniform float migot = 1.0;
uniform float ziarno = 0.0;

float los(vec2 p) {
	return fract(sin(dot(p, vec2(41.3, 289.1))) * 43758.5453);
}

vec4 warstwa(vec2 q, vec4 r, float nr, float od) {
	vec2 t = (q - r.xy) / r.zw;
	if (t.x <= 0.0 || t.y <= 0.0 || t.x >= 1.0 || t.y >= 1.0) {
		return vec4(0.0);
	}
	vec2 k = vec2(mod(nr, 4.0), floor(nr / 4.0));
	vec3 c = textureLod(mimika, vec2((k.x + mix(0.004, 0.996, t.x)) * 0.25, od + (k.y + mix(0.006, 0.994, t.y)) * 0.25), 0.0).rgb;
	vec2 d = abs(t - 0.5) * 2.0;
	return vec4(c, smoothstep(1.0, 0.66, d.x) * smoothstep(1.0, 0.62, d.y));
}

void fragment() {
	vec2 p = UV;
	float gla = smoothstep(szyja.y + 0.07, szyja.y - 0.13, p.y);
	p.y += oddech * 0.0035 * smoothstep(0.35, 0.8, p.y);
	p.x = mix(p.x, 0.5 + (p.x - 0.5) * (1.0 - oddech * 0.004), smoothstep(0.5, 0.9, p.y));
	vec2 o = (p - szyja) * vec2(0.8, 1.0);
	float s = sin(skret.x * gla);
	float c = cos(skret.x * gla);
	o = vec2(c * o.x - s * o.y, s * o.x + c * o.y);
	p = o / vec2(0.8, 1.0) + szyja;
	p.y -= skret.y * gla;
	vec2 q = p;
	for (int i = 0; i < 4; i++) {
		q = p - obrot * (textureLod(glebia, q, 0.0).r - 0.45) * mix(0.25, 1.0, gla);
	}
	q = clamp(q, vec2(0.001), vec2(0.999));
	vec4 z = texture(TEXTURE, q);
	vec3 b = na_srgb(z.rgb);
	vec4 u1 = warstwa(q, usta, ust.x, 0.0);
	vec4 u2 = warstwa(q, usta, ust.y, 0.0);
	b = mix(b, mix(u1.rgb, u2.rgb, ust.z), u1.a);
	vec4 o1 = warstwa(q, oczy, oko.x, 0.5);
	vec4 o2 = warstwa(q, oczy, oko.y, 0.5);
	b = mix(b, mix(o1.rgb, o2.rgb, oko.z), o1.a);
	b = b * migot * (1.0 - 0.35 * smoothstep(0.62, 0.95, UV.y)) + (los(floor(UV * 900.0) + ziarno) - 0.5) * 0.035;
	b = mix(vec3(dot(b, vec3(0.3, 0.59, 0.11))), b, 0.92);
	b = (b - 0.5) * 1.05 + 0.5;
	float a = z.a * (1.0 - smoothstep(0.76, 1.0, UV.y)) * smoothstep(0.0, 0.05, UV.x) * smoothstep(1.0, 0.95, UV.x);
	COLOR = vec4(z_srgb(clamp(b, 0.0, 1.0)), a) * COLOR;
}
