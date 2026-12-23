// Mancha la chapa con ruido para darle un aspecto pintado y sucio.
// Es un único muestreo doble de una textura pequeña: barato incluso en GPUs integradas.
shader_type canvas_item;

uniform sampler2D noise_tex : repeat_enable, filter_linear;
uniform float strength = 0.22;
uniform vec2 scale = vec2(2.2, 1.3);

void fragment() {
	vec4 c = COLOR;
	float n = texture(noise_tex, UV * scale).r;
	float d = texture(noise_tex, UV * scale * 7.0 + vec2(0.37, 0.71)).r;
	c.rgb *= mix(1.0 - strength, 1.0 + strength * 0.4, n) * mix(0.92, 1.05, d);
	c.rgb = mix(c.rgb, c.rgb * vec3(1.06, 0.9, 0.74), smoothstep(0.6, 0.85, n) * 0.5);
	COLOR = c;
}
