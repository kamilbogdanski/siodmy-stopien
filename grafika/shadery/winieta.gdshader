shader_type canvas_item;
#include "przestrzen.gdshaderinc"
void fragment() {
	float r = length((UV - vec2(0.5, 0.46)) * vec2(1.0, 1.08)) * 1.414;
	float a = 0.78 * smoothstep(0.42, 1.0, r);
	a = max(a, 0.85 * (1.0 - smoothstep(0.0, 0.17, UV.y)));
	COLOR = vec4(z_srgb(vec3(0.012, 0.008, 0.012)), kryj(a));
}
