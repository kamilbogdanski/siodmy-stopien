shader_type canvas_item;
#include "przestrzen.gdshaderinc"
// Ziarno filmowe na całym obrazie.
uniform sampler2D ekran : hint_screen_texture, filter_nearest, repeat_disable;
uniform float sila = 0.085;
void fragment() {
	vec3 c = na_srgb(texture(ekran, SCREEN_UV).rgb);
	vec2 p = floor(FRAGCOORD.xy) + floor(TIME * 10.0) * vec2(31.0, 17.0);
	float z = fract(sin(dot(mod(p, 1021.0), vec2(12.9898, 78.233))) * 43758.5453);
	vec3 o = mix(2.0 * c * z, 1.0 - 2.0 * (1.0 - c) * (1.0 - z), step(0.5, c));
	COLOR = vec4(z_srgb(mix(c, o, sila * (1.0 - step(1.0, max(c.r, max(c.g, c.b)))))), 1.0);
}
