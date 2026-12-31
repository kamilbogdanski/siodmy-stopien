shader_type spatial;
// Cień kontaktowy pod stopami.
render_mode unshaded, depth_draw_never, shadows_disabled, fog_disabled, cull_disabled;
void fragment() {
	ALBEDO = vec3(0.0);
	ALPHA = 0.8 * pow(clamp(1.0 - length(UV - 0.5) * 2.0, 0.0, 1.0), 1.3);
}
