shader_type spatial;
// Smuga światła latarki widoczna w powietrzu. Siatka to stożek o długości 1 wzdłuż osi -Z.
render_mode unshaded, blend_add, cull_disabled, depth_draw_never, shadows_disabled, fog_disabled;
uniform float sila = 0.0;
varying float dal;
void vertex() {
	dal = -VERTEX.z;
}
void fragment() {
	ALBEDO = vec3(0.86, 0.93, 1.0);
	ALPHA = pow(1.0 - clamp(dal, 0.0, 1.0), 1.1) * pow(abs(dot(normalize(NORMAL), vec3(0.0, 0.0, 1.0))), 1.6) * sila;
}
