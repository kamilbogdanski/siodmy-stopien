shader_type spatial;
render_mode unshaded, cull_disabled, depth_draw_never, shadows_disabled, fog_disabled;
void fragment() {
	ALBEDO = vec3(0.35, 0.70, 0.80);
	ALPHA = 0.20 * smoothstep(0.0, 0.3, UV.y) * smoothstep(1.0, 0.6, UV.y);
}
