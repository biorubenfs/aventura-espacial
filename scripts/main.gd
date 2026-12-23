extends Node2D
## Prototipo: sala de mandos de la nave.
##
## La escena se monta por código para que el prototipo sea fácil de regenerar.
## En el juego de verdad cada sala será una escena (.tscn) editada en Godot.
##
## Puzle de ejemplo: la tubería pierde vapor. Hay que coger la llave inglesa
## del tablero y usarla en la tubería. El resto de objetos solo reaccionan al
## tocarlos, para que haya siempre algo divertido que hacer.

const ART := "res://assets/art/"
const BIG_PORT := Vector3(860, 390, 205)
const SMALL_PORT := Vector3(1270, 290, 82)
const INV_POS := Vector2(110, 120)
const FLOOR := Rect2(230, 885, 1470, 120)
const HIGHLIGHT := Color(1.22, 1.18, 1.06)
const BTN_COLORS := [Color(1, 0.35, 0.3), Color(1, 0.85, 0.3), Color(0.45, 1, 0.45),
		Color(0.35, 0.85, 1), Color(0.85, 0.5, 1)]

var sfx: Sfx
var robot: Robot
var hotspots: Array[Dictionary] = []
var hovered := ""
var busy := false
var has_wrench := false
var pipe_fixed := false
var lamp_swinging := false

var _t := 0.0
var _add_mat: CanvasItemMaterial
var _grime_mat: ShaderMaterial
var _cursor_normal: Texture2D
var _cursor_hover: Texture2D

var planet: Sprite2D
var comet: Sprite2D
var wrench: Sprite2D
var pipe_group: Node2D
var needle: Sprite2D
var bulb: Sprite2D
var bulb_glow: Sprite2D
var patch: Sprite2D
var steam: CPUParticles2D
var hiss: AudioStreamPlayer
var console_group: Node2D
var buttons: Array[Sprite2D] = []
var leds: Array[Sprite2D] = []
var screen_wave: Sprite2D
var screen_happy: Sprite2D
var screen_glow: Sprite2D
var lamp: Node2D
var lamp_light: Sprite2D
var jar_group: Node2D
var alien: Sprite2D
var bubbles_burst: CPUParticles2D
var porthole_big: Sprite2D
var porthole_small: Sprite2D
var ui: CanvasLayer
var inv_slot: Sprite2D
var inv_icon: Sprite2D
var thought: Node2D


func _ready() -> void:
	randomize()
	_add_mat = CanvasItemMaterial.new()
	_add_mat.blend_mode = CanvasItemMaterial.BLEND_MODE_ADD
	_grime_mat = _make_grime()
	sfx = Sfx.new()
	add_child(sfx)

	_build_space()
	_build_room()
	_build_pipe()
	wrench = _spr("wrench", Vector2(555, 628))
	wrench.rotation_degrees = -20
	_build_console()

	var depth := Node2D.new()  # ordena robot y tarro según su altura en pantalla
	depth.y_sort_enabled = true
	add_child(depth)
	_build_jar(depth)
	robot = Robot.new()
	robot.sfx = sfx
	robot.position = Vector2(700, 950)
	depth.add_child(robot)

	_build_lamp()
	_build_dust()
	_spr("fg_left", Vector2(0, 820), self, false)
	_spr("fg_right", Vector2(1620, 820), self, false)
	_spr("vignette", Vector2(960, 540))
	_build_ui()
	_define_hotspots()

	sfx.loop("hum", -16.0)
	hiss = sfx.loop("hiss", -20.0)
	_handle_cmdline()


# ------------------------------------------------------------------ montaje
func _spr(file: String, pos: Vector2, parent: Node = self, centered := true) -> Sprite2D:
	var s := Sprite2D.new()
	s.texture = load(ART + file + ".svg")
	s.centered = centered
	s.position = pos
	parent.add_child(s)
	return s


func _glow(pos: Vector2, parent: Node, col: Color, size: float) -> Sprite2D:
	var g := _spr("soft", pos, parent)
	g.material = _add_mat
	g.modulate = col
	g.scale = Vector2(size, size)
	return g


func _make_grime() -> ShaderMaterial:
	var noise := FastNoiseLite.new()
	noise.noise_type = FastNoiseLite.TYPE_SIMPLEX_SMOOTH
	noise.frequency = 0.012
	noise.fractal_octaves = 4
	var tex := NoiseTexture2D.new()
	tex.width = 512
	tex.height = 512
	tex.seamless = true
	tex.noise = noise
	var mat := ShaderMaterial.new()
	mat.shader = load("res://shaders/grime.gdshader")
	mat.set_shader_parameter("noise_tex", tex)
	return mat


func _build_space() -> void:
	var layer := Node2D.new()
	add_child(layer)
	_spr("space", Vector2(960, 540), layer)
	for i in 34:
		var port := BIG_PORT if i < 26 else SMALL_PORT
		var p := Vector2(port.x, port.y) + Vector2.from_angle(randf() * TAU) * sqrt(randf()) * port.z
		var st := _spr("spark", p, layer)
		st.scale = Vector2.ONE * randf_range(0.2, 0.45)
		var tw := create_tween().set_loops()
		tw.tween_interval(randf() * 2.0)
		tw.tween_property(st, "modulate:a", 0.15, randf_range(0.6, 1.6)).set_trans(Tween.TRANS_SINE)
		tw.tween_property(st, "modulate:a", 1.0, randf_range(0.6, 1.6)).set_trans(Tween.TRANS_SINE)
	planet = _spr("planet", Vector2(800, 430), layer)  # delante de las estrellas
	planet.scale = Vector2(0.9, 0.9)
	comet = _spr("comet", Vector2(-400, -400), layer)
	comet.visible = false


func _build_room() -> void:
	var wall := _spr("wall", Vector2(960, 540))
	wall.material = _grime_mat
	porthole_big = _spr("porthole_big", Vector2(BIG_PORT.x, BIG_PORT.y))
	porthole_small = _spr("porthole_small", Vector2(SMALL_PORT.x, SMALL_PORT.y))


func _build_pipe() -> void:
	pipe_group = Node2D.new()
	add_child(pipe_group)
	var pipe := _spr("pipe", Vector2(120, 70), pipe_group, false)
	pipe.material = _grime_mat
	needle = _spr("needle", Vector2(372, 330), pipe_group)
	needle.rotation = 0.8
	bulb_glow = _glow(Vector2(210, 232), pipe_group, Color(1, 0.25, 0.15, 0.8), 1.7)
	bulb = _spr("bulb", Vector2(210, 230), pipe_group)
	bulb.modulate = Color(1, 0.4, 0.3)
	_spr("bulb_cage", Vector2(210, 230), pipe_group)
	patch = _spr("patch", Vector2(273, 652), pipe_group)
	patch.visible = false

	steam = CPUParticles2D.new()
	steam.position = Vector2(292, 650)
	steam.texture = load(ART + "soft.svg")
	steam.amount = 40
	steam.lifetime = 1.4
	steam.direction = Vector2(1, -0.25)
	steam.spread = 18.0
	steam.initial_velocity_min = 110.0
	steam.initial_velocity_max = 170.0
	steam.gravity = Vector2(0, -70)
	steam.damping_min = 40.0
	steam.damping_max = 60.0
	steam.scale_amount_min = 0.35
	steam.scale_amount_max = 0.6
	var curve := Curve.new()
	curve.max_value = 2.0
	curve.add_point(Vector2(0, 0.4))
	curve.add_point(Vector2(1, 1.8))
	steam.scale_amount_curve = curve
	var grad := Gradient.new()
	grad.set_color(0, Color(1, 1, 1, 0))
	grad.set_color(1, Color(1, 1, 1, 0))
	grad.add_point(0.12, Color(0.95, 0.95, 0.9, 0.75))
	steam.color_ramp = grad
	pipe_group.add_child(steam)


func _build_console() -> void:
	console_group = Node2D.new()
	add_child(console_group)
	var c := _spr("console", Vector2(1420, 450), console_group, false)
	c.material = _grime_mat
	screen_glow = _glow(Vector2(1645, 514), console_group, Color(0.4, 1, 0.55, 0.22), 3.2)
	screen_glow.scale = Vector2(3.4, 1.6)
	screen_wave = _spr("screen_wave", Vector2(1645, 514), console_group)
	screen_happy = _spr("screen_happy", Vector2(1645, 514), console_group)
	screen_happy.visible = false
	for i in 5:
		var b := _spr("btn", Vector2(1530 + 60 * i, 598), console_group)
		b.modulate = BTN_COLORS[i].darkened(0.45)
		buttons.append(b)
	for i in 4:
		var l := _glow(Vector2(1670 + i * 22, 678), console_group, Color(1, 0.7, 0.25, 0.0), 0.32)
		leds.append(l)


func _build_jar(parent: Node) -> void:
	jar_group = Node2D.new()
	jar_group.position = Vector2(1200, 880)
	parent.add_child(jar_group)
	var back := _spr("jar_back", Vector2.ZERO, jar_group, false)
	back.offset = Vector2(-100, -275)
	alien = _spr("alien", Vector2(0, -140), jar_group)
	alien.scale = Vector2(0.95, 0.95)
	var idle := _bubbles(4, false)
	idle.emitting = true
	bubbles_burst = _bubbles(18, true)
	var front := _spr("jar_front", Vector2.ZERO, jar_group, false)
	front.offset = Vector2(-100, -275)


func _bubbles(amount: int, burst: bool) -> CPUParticles2D:
	var p := CPUParticles2D.new()
	p.position = Vector2(0, -110)
	p.texture = load(ART + "ring.svg")
	p.amount = amount
	p.lifetime = 1.6
	p.one_shot = burst
	p.emitting = false
	p.explosiveness = 0.7 if burst else 0.0
	p.emission_shape = CPUParticles2D.EMISSION_SHAPE_RECTANGLE
	p.emission_rect_extents = Vector2(40, 30)
	p.direction = Vector2(0, -1)
	p.spread = 15.0
	p.gravity = Vector2(0, -30)
	p.initial_velocity_min = 20.0
	p.initial_velocity_max = 60.0
	p.scale_amount_min = 0.06
	p.scale_amount_max = 0.14
	p.color = Color(0.85, 1, 0.97, 0.75)
	jar_group.add_child(p)
	return p


func _build_lamp() -> void:
	lamp = Node2D.new()
	lamp.position = Vector2(1130, 98)
	add_child(lamp)
	var l := _spr("lamp", Vector2.ZERO, lamp, false)
	l.offset = Vector2(-80, 0)
	lamp_light = _spr("light_cone", Vector2(0, 300), lamp, false)
	lamp_light.offset = Vector2(-450, 0)
	lamp_light.material = _add_mat
	lamp_light.modulate = Color(1, 0.9, 0.7, 0.3)
	_glow(Vector2(0, 306), lamp, Color(1, 0.85, 0.5, 0.6), 3.0)


func _build_dust() -> void:
	var p := CPUParticles2D.new()
	p.position = Vector2(1130, 640)
	p.texture = load(ART + "soft.svg")
	p.material = _add_mat
	p.amount = 40
	p.lifetime = 7.0
	p.preprocess = 7.0
	p.emission_shape = CPUParticles2D.EMISSION_SHAPE_RECTANGLE
	p.emission_rect_extents = Vector2(230, 260)
	p.spread = 180.0
	p.gravity = Vector2(0, 3)
	p.initial_velocity_min = 4.0
	p.initial_velocity_max = 14.0
	p.scale_amount_min = 0.05
	p.scale_amount_max = 0.12
	var grad := Gradient.new()
	grad.set_color(0, Color(1, 0.9, 0.6, 0))
	grad.set_color(1, Color(1, 0.9, 0.6, 0))
	grad.add_point(0.5, Color(1, 0.9, 0.6, 0.5))
	p.color_ramp = grad
	add_child(p)


func _build_ui() -> void:
	ui = CanvasLayer.new()
	add_child(ui)
	inv_slot = _spr("slot", INV_POS, ui)
	inv_icon = _spr("wrench", INV_POS, ui)
	inv_icon.scale = Vector2(0.62, 0.62)
	inv_icon.rotation = -0.5
	inv_icon.visible = false
	thought = Node2D.new()
	thought.visible = false
	ui.add_child(thought)
	_spr("bubble", Vector2.ZERO, thought)
	var icon := _spr("wrench", Vector2(0, -20), thought)
	icon.scale = Vector2(0.75, 0.75)
	icon.rotation = -0.3

	_cursor_normal = load(ART + "cursor.svg")
	_cursor_hover = load(ART + "cursor_hover.svg")
	Input.set_custom_mouse_cursor(_cursor_normal, Input.CURSOR_ARROW, Vector2(6, 4))


# ---------------------------------------------------------- puntos calientes
func _define_hotspots() -> void:
	# Por orden de dibujo: los últimos tienen prioridad si se solapan.
	hotspots = [
		{name = "porthole", rect = Rect2(620, 150, 480, 480), node = porthole_big,
				stand = Vector2(880, 925), face = 1, action = _act_porthole},
		{name = "porthole_small", rect = Rect2(1160, 180, 220, 220), node = porthole_small,
				stand = Vector2(1180, 935), face = 1, action = _act_porthole},
		{name = "pipe", rect = Rect2(215, 230, 205, 570), node = pipe_group,
				stand = Vector2(370, 935), face = -1, action = _act_pipe},
		{name = "wrench", rect = Rect2(480, 570, 160, 110), node = wrench,
				stand = Vector2(560, 925), face = 1, action = _act_wrench, cond = func(): return not has_wrench},
		{name = "console", rect = Rect2(1440, 450, 400, 380), node = console_group,
				stand = Vector2(1480, 945), face = 1, action = _act_console},
		{name = "alien", rect = Rect2(1110, 600, 180, 290), node = jar_group,
				stand = Vector2(1065, 930), face = 1, action = _act_alien},
		{name = "lamp", rect = Rect2(1060, 280, 140, 140), node = lamp,
				action = _act_lamp, instant = true},
	]


func _hotspot_at(pos: Vector2) -> Dictionary:
	for i in range(hotspots.size() - 1, -1, -1):
		var h: Dictionary = hotspots[i]
		if h.has("cond") and not h.cond.call():
			continue
		if h.rect.has_point(pos):
			return h
	return {}


func _find(hname: String) -> Dictionary:
	for h in hotspots:
		if h.name == hname:
			return h
	return {}


func _set_highlight(hname: String, on: bool) -> void:
	var h := _find(hname)
	if h.is_empty():
		return
	var node: CanvasItem = h.node
	create_tween().tween_property(node, "modulate", HIGHLIGHT if on else Color.WHITE, 0.15)


# ------------------------------------------------------------------ entrada
func _unhandled_input(event: InputEvent) -> void:
	if event is InputEventMouseButton and event.pressed and event.button_index == MOUSE_BUTTON_LEFT:
		_on_click(get_global_mouse_position())
	elif event is InputEventKey and event.pressed and not event.echo:
		if event.keycode == KEY_F11:
			var full := DisplayServer.window_get_mode() == DisplayServer.WINDOW_MODE_FULLSCREEN
			DisplayServer.window_set_mode(DisplayServer.WINDOW_MODE_WINDOWED if full
					else DisplayServer.WINDOW_MODE_FULLSCREEN)


func _on_click(pos: Vector2) -> void:
	var h := _hotspot_at(pos)
	if not h.is_empty() and h.get("instant", false):
		h.action.call()
		return
	if busy:
		return
	if h.is_empty():
		_ripple(pos)
		robot.walk_to(Vector2(clampf(pos.x, FLOOR.position.x, FLOOR.end.x),
				clampf(pos.y, FLOOR.position.y, FLOOR.end.y)))
		return
	await _run_hotspot(h)


func _run_hotspot(h: Dictionary) -> void:
	if h.get("instant", false):
		await h.action.call()
		return
	busy = true
	await robot.walk_to(h.stand)
	robot.set_facing(h.face)
	await h.action.call()
	busy = false


func _ripple(pos: Vector2) -> void:
	sfx.play("tap", -10.0, 0.1)
	var r := _spr("ring", pos, ui)
	r.scale = Vector2(0.2, 0.08)
	var tw := create_tween().set_parallel(true)
	tw.tween_property(r, "scale", Vector2(0.8, 0.3), 0.45).set_trans(Tween.TRANS_QUAD).set_ease(Tween.EASE_OUT)
	tw.tween_property(r, "modulate:a", 0.0, 0.45)
	tw.chain().tween_callback(r.queue_free)


# ----------------------------------------------------------------- acciones
func _act_wrench() -> void:
	await robot.reach(-2.6, 0.12)
	sfx.play("pickup", -4.0)
	has_wrench = true
	var fly := _spr("wrench", wrench.position, ui)
	fly.rotation = wrench.rotation
	wrench.visible = false
	robot.lower_arm()
	var tw := create_tween().set_parallel(true)
	tw.tween_property(fly, "position", INV_POS, 0.7).set_trans(Tween.TRANS_BACK).set_ease(Tween.EASE_IN_OUT)
	tw.tween_property(fly, "rotation", -0.5, 0.7)
	tw.tween_property(fly, "scale", Vector2(0.62, 0.62), 0.7)
	await tw.finished
	fly.queue_free()
	inv_icon.visible = true
	_pop(inv_slot)
	sfx.play("sparkle", -8.0)


func _act_pipe() -> void:
	if pipe_fixed:
		sfx.play("beep4", -8.0)
		_pop(patch)
		await robot.hop(30.0)
		return
	if not has_wrench:
		sfx.play("hmm", -3.0)
		await robot.shake_head()
		await _think_wrench()
		return
	inv_icon.visible = false
	robot.hold_tool(true)
	for i in 3:
		await robot.swing_tool()
		sfx.play("clank", -4.0, 0.08)
		_sparks(Vector2(282, 650), 6, false)
		await get_tree().create_timer(0.12).timeout
	pipe_fixed = true
	steam.emitting = false
	create_tween().tween_property(hiss, "volume_db", -60.0, 0.6)
	patch.visible = true
	patch.scale = Vector2(0.3, 0.3)
	create_tween().tween_property(patch, "scale", Vector2.ONE, 0.35).set_trans(Tween.TRANS_BACK).set_ease(Tween.EASE_OUT)
	create_tween().tween_property(needle, "rotation", -0.85, 0.9).set_trans(Tween.TRANS_ELASTIC).set_ease(Tween.EASE_OUT)
	create_tween().tween_property(bulb, "modulate", Color(0.5, 1, 0.45), 0.3)
	create_tween().tween_property(bulb_glow, "modulate", Color(0.4, 1, 0.35, 0.8), 0.3)
	robot.hold_tool(false)
	await robot.lower_arm()
	inv_icon.visible = true
	sfx.play("happy", -3.0)
	_sparks(Vector2(300, 620), 36, true)
	await robot.celebrate()


func _think_wrench() -> void:
	thought.position = robot.position + Vector2(110, -400)
	thought.scale = Vector2.ZERO
	thought.visible = true
	var tw := create_tween()
	tw.tween_property(thought, "scale", Vector2.ONE, 0.3).set_trans(Tween.TRANS_BACK).set_ease(Tween.EASE_OUT)
	var wig := create_tween()  # la llave del tablero se menea: ¡pista!
	for a in [-14.0, -26.0, -14.0, -26.0, -20.0]:
		wig.tween_property(wrench, "rotation_degrees", a, 0.12)
	await get_tree().create_timer(1.8).timeout
	tw = create_tween()
	tw.tween_property(thought, "scale", Vector2.ZERO, 0.2).set_trans(Tween.TRANS_BACK).set_ease(Tween.EASE_IN)
	await tw.finished
	thought.visible = false


func _act_porthole() -> void:
	robot.look_up(true)
	await get_tree().create_timer(0.3).timeout
	sfx.play("whoosh", -3.0)
	var from := Vector2(560, 180)
	var to := Vector2(1200, 560)
	comet.position = from
	comet.rotation = (to - from).angle()
	comet.visible = true
	var tw := create_tween()
	tw.tween_property(comet, "position", to, 1.5).set_trans(Tween.TRANS_SINE).set_ease(Tween.EASE_IN_OUT)
	await tw.finished
	comet.visible = false
	sfx.play("sparkle", -6.0)
	await get_tree().create_timer(0.3).timeout
	robot.look_up(false)
	await robot.hop()


func _act_console() -> void:
	await robot.reach(-2.0, 0.05)
	var notes := ["beep1", "beep2", "beep3", "beep4", "beep3"]
	for i in buttons.size():
		_flash_button(i)
		sfx.play(notes[i], -6.0)
		await get_tree().create_timer(0.16).timeout
	screen_wave.visible = false
	screen_happy.visible = true
	_pop(screen_happy)
	sfx.play("happy", -6.0)
	await robot.lower_arm()
	await robot.hop()
	get_tree().create_timer(3.0).timeout.connect(func():
		screen_happy.visible = false
		screen_wave.visible = true)


func _flash_button(i: int) -> void:
	var b := buttons[i]
	b.modulate = BTN_COLORS[i].lightened(0.25)
	b.scale = Vector2(1.25, 1.25)
	var tw := create_tween().set_parallel(true)
	tw.tween_property(b, "modulate", BTN_COLORS[i].darkened(0.45), 0.8)
	tw.tween_property(b, "scale", Vector2.ONE, 0.25).set_trans(Tween.TRANS_BACK)


func _act_alien() -> void:
	sfx.play("giggle", -3.0)
	bubbles_burst.restart()
	var base := Vector2(0, -140)
	for i in 3:
		sfx.play("boing", -10.0, 0.15)
		var tw := create_tween()
		tw.tween_property(alien, "scale", Vector2(1.2, 0.75), 0.09)
		tw.tween_property(alien, "scale", Vector2(0.8, 1.2), 0.1)
		tw.parallel().tween_property(alien, "position", base + Vector2(0, -26), 0.14) \
				.set_trans(Tween.TRANS_QUAD).set_ease(Tween.EASE_OUT)
		tw.tween_property(alien, "position", base, 0.14).set_trans(Tween.TRANS_QUAD).set_ease(Tween.EASE_IN)
		tw.parallel().tween_property(alien, "scale", Vector2(0.95, 0.95), 0.14)
		await tw.finished
	await robot.hop(30.0)


func _act_lamp() -> void:
	if lamp_swinging:
		return
	lamp_swinging = true
	robot.look_up(true)
	sfx.play("creak", -6.0)
	var tw := create_tween()
	for a in [0.32, -0.26, 0.19, -0.12, 0.06, 0.0]:
		tw.tween_property(lamp, "rotation", a, 0.45).set_trans(Tween.TRANS_SINE).set_ease(Tween.EASE_IN_OUT)
	await tw.finished
	robot.look_up(false)
	lamp_swinging = false


func _pop(node: Node2D) -> void:
	var s := node.scale
	node.scale = s * 1.3
	create_tween().tween_property(node, "scale", s, 0.35).set_trans(Tween.TRANS_BACK).set_ease(Tween.EASE_OUT)


func _sparks(pos: Vector2, amount: int, confetti: bool) -> void:
	var p := CPUParticles2D.new()
	p.position = pos
	p.texture = load(ART + "spark.svg")
	p.one_shot = true
	p.explosiveness = 1.0
	p.amount = amount
	p.lifetime = 1.4 if confetti else 0.4
	p.spread = 180.0
	p.initial_velocity_min = 150.0 if confetti else 80.0
	p.initial_velocity_max = 380.0 if confetti else 180.0
	p.gravity = Vector2(0, 420 if confetti else 200)
	p.angular_velocity_min = -300.0
	p.angular_velocity_max = 300.0
	p.scale_amount_min = 0.3 if confetti else 0.15
	p.scale_amount_max = 0.6 if confetti else 0.3
	if confetti:
		var g := Gradient.new()
		g.set_color(0, Color(1, 0.4, 0.35))
		g.set_color(1, Color(0.7, 0.5, 1))
		g.add_point(0.33, Color(1, 0.85, 0.3))
		g.add_point(0.66, Color(0.4, 0.9, 1))
		p.color_initial_ramp = g
	else:
		p.color = Color(1, 0.85, 0.5)
	ui.add_child(p)
	p.emitting = true
	p.finished.connect(p.queue_free)


# ------------------------------------------------------------------- vida
func _process(delta: float) -> void:
	_t += delta
	planet.position = Vector2(800 + sin(_t * 0.05) * 30.0, 430 + cos(_t * 0.04) * 12.0)
	planet.rotation = sin(_t * 0.03) * 0.03
	if not pipe_fixed:
		needle.rotation = 0.8 + sin(_t * 23.0) * 0.06 + sin(_t * 7.0) * 0.04
		bulb_glow.modulate.a = 0.45 + 0.4 * absf(sin(_t * 3.0))
	screen_wave.scale.y = 1.0 + 0.18 * sin(_t * 5.0)
	screen_glow.modulate.a = 0.2 + 0.04 * sin(_t * 31.0)
	lamp_light.modulate.a = 0.3 + 0.02 * sin(_t * 17.0) + (0.04 * randf() if randf() < 0.03 else 0.0)
	for i in leds.size():
		if randf() < delta * 1.5:
			leds[i].modulate.a = 0.9 if leds[i].modulate.a < 0.5 else 0.0
	if alien.scale.is_equal_approx(Vector2(0.95, 0.95)):
		alien.position.y = -140.0 + sin(_t * 1.7) * 4.0

	var h := _hotspot_at(get_global_mouse_position())
	var hn: String = h.get("name", "")
	if hn != hovered:
		_set_highlight(hovered, false)
		_set_highlight(hn, true)
		hovered = hn
		Input.set_custom_mouse_cursor(_cursor_hover if hn != "" else _cursor_normal,
				Input.CURSOR_ARROW, Vector2(6, 4))


# ----------------------------------------------------- capturas y pruebas
## Argumentos tras `--`:
##   --demo=wrench,pipe,console   ejecuta esas interacciones en orden
##   --shot=/ruta.png --shot-delay=3   guarda una captura y sale
func _handle_cmdline() -> void:
	var args := {}
	for a in OS.get_cmdline_user_args():
		var kv := a.trim_prefix("--").split("=", true, 1)
		args[kv[0]] = kv[1] if kv.size() > 1 else ""
	if args.has("demo"):
		_run_demo(args["demo"])
	if args.has("shot"):
		_take_shot(args["shot"], float(args.get("shot-delay", "2")))


func _run_demo(steps: String) -> void:
	await get_tree().create_timer(0.5).timeout
	for step in steps.split(","):
		var h := _find(step)
		if h.is_empty():
			push_warning("Paso de demo desconocido: " + step)
			continue
		await _run_hotspot(h)
		await get_tree().create_timer(0.2).timeout
	print("DEMO_OK wrench=%s fixed=%s" % [has_wrench, pipe_fixed])


func _take_shot(path: String, delay: float) -> void:
	await get_tree().create_timer(delay).timeout
	await RenderingServer.frame_post_draw
	get_viewport().get_texture().get_image().save_png(path)
	get_tree().quit()
