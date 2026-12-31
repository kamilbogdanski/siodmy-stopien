shader_type canvas_item;
#include "przestrzen.gdshaderinc"
uniform float szarosc = 0.35;
uniform float kontrast = 1.08;
uniform float jasnosc = 1.0;
void fragment() {
	vec4 c = texture(TEXTURE, UV);
	c.rgb = na_srgb(c.rgb);
	float s = dot(c.rgb, vec3(0.3, 0.59, 0.11));
	c.rgb = mix(c.rgb, vec3(s) * mix(vec3(1.0), vec3(1.07, 0.98, 0.84), step(szarosc, 0.5)), szarosc);
	c.rgb = ((c.rgb - 0.5) * kontrast + 0.5) * jasnosc;
	c.rgb = z_srgb(clamp(c.rgb, 0.0, 1.0));
	COLOR = c * COLOR;
}
