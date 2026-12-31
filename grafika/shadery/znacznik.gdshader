shader_type spatial;
render_mode unshaded, depth_draw_never, shadows_disabled, fog_disabled, cull_disabled;
uniform float widac = 0.0;
void fragment() {
	float r = length(UV - 0.5) * 2.0;
	ALBEDO = vec3(1.0, 0.47, 0.138);
	ALPHA = smoothstep(0.78, 0.84, r) * smoothstep(1.0, 0.94, r) * widac;
}
