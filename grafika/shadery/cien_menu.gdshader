shader_type canvas_item;
#include "przestrzen.gdshaderinc"
// Przyciemnia lewą stronę i dół obrazu pod napisami menu.
void fragment() {
	float a = mix(0.95, 0.0, smoothstep(0.06, 0.62, UV.x));
	a = max(a, 0.8 * smoothstep(0.7, 1.0, UV.y));
	COLOR = vec4(z_srgb(vec3(0.012, 0.008, 0.012)), kryj(a) * COLOR.a);
}
