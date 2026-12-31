shader_type spatial;
// Kadr tła za bryłą wnętrza: wypełnia miejsca, których bryła nie zakrywa.
render_mode unshaded, cull_disabled, fog_disabled, shadows_disabled;
#include "swiatlo.gdshaderinc"
uniform sampler2D tlo : source_color, filter_linear_mipmap;
uniform sampler2D energia : filter_linear_mipmap, hint_default_black;
uniform float jasnosc = 1.0;
void fragment() {
	ALBEDO = rozswietl(texture(tlo, UV).rgb, texture(energia, UV).r) * jasnosc;
}
