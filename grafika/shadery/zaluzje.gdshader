shader_type canvas_item;
#include "przestrzen.gdshaderinc"
// Tło ekranów: ciepły półmrok i światło wpadające przez żaluzje.
uniform vec4 jasny : source_color = vec4(0.169, 0.114, 0.071, 1.0);
uniform vec4 ciemny : source_color = vec4(0.047, 0.035, 0.039, 1.0);
uniform vec2 ognisko = vec2(0.5, 0.0);
uniform float promien = 0.62;
uniform float paski = 0.045;
uniform float zanik_dolu = 0.0;
uniform vec2 rozmiar = vec2(1280.0, 760.0);
void fragment() {
	vec2 p = UV * rozmiar;
	float r = length((UV - ognisko) * vec2(1.0, 0.72)) / promien;
	vec4 c = mix(vec4(na_srgb(jasny.rgb), jasny.a), vec4(na_srgb(ciemny.rgb), ciemny.a), clamp(r, 0.0, 1.0));
	float y = mod(p.y * 0.99 + p.x * 0.139, 34.0);
	float s = smoothstep(13.0, 17.0, y) * (1.0 - smoothstep(25.0, 29.0, y));
	c.rgb += vec3(1.0, 0.807, 0.541) * s * paski;
	c.rgb = z_srgb(c.rgb);
	COLOR = c;
}
