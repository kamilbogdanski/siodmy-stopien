shader_type canvas_item;
#include "przestrzen.gdshaderinc"
// Ciemność pod oknem rozmowy: u góry przezroczysta, niżej pełna.
void fragment() {
	float a = UV.y < 0.42 ? UV.y / 0.42 * 0.9 : mix(0.9, 1.0, clamp((UV.y - 0.42) / 0.18, 0.0, 1.0));
	COLOR = vec4(z_srgb(vec3(0.024, 0.02, 0.027)), kryj(a));
}
