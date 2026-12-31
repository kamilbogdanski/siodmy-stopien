shader_type spatial;
// Skóra, tkanina i włosy postaci w świetle prawdziwych lamp wnętrza.
render_mode cull_disabled, ambient_light_disabled, fog_disabled;

uniform sampler2D kolor : source_color, filter_linear_mipmap_anisotropic;
uniform sampler2D faktura : hint_default_transparent, filter_linear_mipmap_anisotropic; // RG normalne, B połysk
uniform float ekspozycja = 1.0;
uniform vec3 otoczenie = vec3(0.05, 0.08, 0.1);

varying float zaglebienie;
varying float skora;
varying float gladkosc;

void vertex() {
	zaglebienie = COLOR.r;
}

void fragment() {
	vec4 t = texture(kolor, UV);
	vec3 f = texture(faktura, UV).rgb;
	ALBEDO = t.rgb;
	ALPHA = t.a;
	ALPHA_SCISSOR_THRESHOLD = 0.42;
	NORMAL_MAP = vec3(f.rg, 1.0);
	NORMAL_MAP_DEPTH = 1.1;
	gladkosc = f.b;
	skora = smoothstep(0.06, 0.24, t.r - t.b) * smoothstep(0.16, 0.36, t.r);
	float ao = mix(zaglebienie, 1.0, 0.12);
	vec3 n = (INV_VIEW_MATRIX * vec4(NORMAL, 0.0)).xyz;
	EMISSION = t.rgb * otoczenie * (0.65 + 0.55 * n.y) * 1.25 * ao * ao;
	ROUGHNESS = 0.7;
	SPECULAR = 0.3;
}

void light() {
	float ao = mix(zaglebienie, 1.0, 0.12);
	vec3 c = LIGHT_COLOR * ATTENUATION / PI * (SPECULAR_AMOUNT < 0.01 ? 0.25 : ekspozycja);
	float n = dot(NORMAL, LIGHT);
	// miękkie przejście w cień, na skórze cieplejsze
	vec3 zawin = mix(vec3(0.10), vec3(0.46, 0.24, 0.17), skora);
	vec3 d = max(vec3(0.0), (vec3(n) + zawin) / (1.0 + zawin));
	DIFFUSE_LIGHT += c * d * d * (1.6 - 0.6 * d) * mix(0.42, 1.0, ao) * mix(vec3(1.0), vec3(1.06, 0.98, 0.95), skora);
	float r = mix(0.74, 0.30, gladkosc);
	float a2 = r * r * r * r;
	float nv = clamp(dot(NORMAL, VIEW), 0.05, 1.0);
	vec3 h = normalize(LIGHT + VIEW);
	float nh = clamp(dot(NORMAL, h), 0.0, 1.0);
	float q = nh * nh * (a2 - 1.0) + 1.0;
	float odbicie = a2 / (PI * q * q) * (0.045 + 0.55 * pow(1.0 - clamp(dot(h, VIEW), 0.0, 1.0), 5.0)) / (max(0.08, nv) * 0.6 + 0.4);
	float brzeg = pow(1.0 - nv, 3.0) * max(0.0, n * 0.6 + 0.4) * 0.3;
	SPECULAR_LIGHT += c * (max(0.0, n) * odbicie * 0.55 + brzeg * 0.5) * ao;
}
