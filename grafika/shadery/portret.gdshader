shader_type canvas_item;
#include "przestrzen.gdshaderinc"
void fragment() {
	vec4 c = texture(TEXTURE, UV);
	c.rgb = na_srgb(c.rgb);
	float s = dot(c.rgb, vec3(0.3, 0.59, 0.11));
	c.rgb = (mix(vec3(s), c.rgb, 0.86) - 0.5) * 1.06 + 0.5;
	c.a *= 1.0 - smoothstep(0.74, 1.0, UV.y);
	c.rgb = z_srgb(clamp(c.rgb, 0.0, 1.0));
	COLOR = c * COLOR;
}
