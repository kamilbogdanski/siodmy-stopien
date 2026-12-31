shader_type spatial;
// Miękka poświata wokół lampy, zawsze przodem do kamery.
render_mode unshaded, blend_add, depth_test_disabled, depth_draw_never, shadows_disabled, fog_disabled;
instance uniform float sila = 0.05;
instance uniform vec4 barwa : source_color = vec4(1.0);
void vertex() {
	MODELVIEW_MATRIX = VIEW_MATRIX * mat4(INV_VIEW_MATRIX[0] * length(MODEL_MATRIX[0].xyz), INV_VIEW_MATRIX[1] * length(MODEL_MATRIX[1].xyz), INV_VIEW_MATRIX[2], MODEL_MATRIX[3]);
}
void fragment() {
	float r = length(UV - 0.5) * 2.0;
	ALBEDO = barwa.rgb;
	ALPHA = clamp(exp(-r * r * 4.84) - 0.008 * r, 0.0, 1.0) * sila;
}
