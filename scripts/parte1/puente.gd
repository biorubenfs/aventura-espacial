extends Scenario
## P1E1 — El puente de mando (docs/historia.md).
##
## Puzle 1: coger el trapo del perchero → limpiar el telescopio → mirar: revelación.
## Puzle 2: Blub enseña su secuencia de colores → repetirla en la consola: rumbo
##          puesto y apagón. Luego la puerta lleva a la sala de máquinas (fin de la demo).
##
## Banderas: p1_intro_vista, p1_trapo_cogido, p1_telescopio_limpio, p1_revelacion,
##           p1_codigo_visto, p1_rumbo_puesto.

signal _console_closed

## Secuencia de Blub: rojo ●, amarillo ★, azul ■. Es también el saludo de su especie (P4E1).
const SEQ: Array[int] = [0, 1, 3]
const COLORS := [Color("e0503a"), Color("f2c33a"), Color("5fbf4a"), Color("3f8fd8"), Color("a86ad8")]
const GLYPHS := ["circulo", "estrella", "triangulo", "cuadrado", "corazon"]
const BLUB_FELIZ := "res://assets/art/personajes/blub/blub.svg"
const BLUB_TRISTE := "res://assets/art/personajes/blub/blub_triste.svg"
const MAQUINAS := "res://scenes/parte1/maquinas.tscn"
const INVERNADERO := "res://scenes/parte1/invernadero.tscn"
const DARK := Color(0.5, 0.55, 0.75)
const BLUB_Y := -140.0
const RADIO_SONG := "radio"

@onready var blub: Sprite2D = %Blub
@onready var tarro: Node2D = %Tarro

var _blub_busy := false
var _bubbles_burst: CPUParticles2D
var _lamp_swinging := false
var _said := {}
var _entered: Array[int] = []
var _console_layer: CanvasLayer
var _console_buttons: Array[TextureButton] = []
var _console_result := ""
var _view: Sprite2D


func _ready() -> void:
	_build_fx()
	super._ready()


# ------------------------------------------------------------ estado visual
func _f(flag: String) -> bool:
	return GameState.has_flag(flag)


func update_visuals() -> void:
	%Trapo.visible = not _f("p1_trapo_cogido")
	%Mancha.visible = not _f("p1_telescopio_limpio")
	blub.texture = load(BLUB_FELIZ if _f("p1_revelacion") else BLUB_TRISTE)
	%Ruta.visible = _f("p1_rumbo_puesto")
	_set_power(_has_power(), false)
	if _f("p1_rumbo_puesto") and _has_power():
		%PantallaOnda.visible = false
		%PantallaFeliz.visible = true


## Hay luz hasta que se pone rumbo (apagón) y vuelve cuando arranca el motor (P1E2).
func _has_power() -> bool:
	return not _f("p1_rumbo_puesto") or _f("p1_motor_en_marcha")


func _set_power(on: bool, animate: bool) -> void:
	var t := 1.2 if animate else 0.0
	var tw := create_tween().set_parallel(true)
	tw.tween_property(%Apagon, "color", Color.WHITE if on else DARK, maxf(t, 0.01))
	tw.tween_property(%ConoLuz, "modulate:a", 0.3 if on else 0.0, maxf(t, 0.01))
	tw.tween_property(%BrilloLampara, "modulate:a", 0.6 if on else 0.0, maxf(t, 0.01))
	tw.tween_property(%BrilloPantalla, "modulate:a", 0.22 if on else 0.0, maxf(t, 0.01))
	%PantallaOnda.visible = on
	%PantallaFeliz.visible = false
	for i in 5:
		(%Botones.get_child(i) as Sprite2D).modulate = COLORS[i].darkened(0.45) if on else Color(0.35, 0.35, 0.35)
	if not on:
		Audio.stop_ambient("hum", t)


# ------------------------------------------------------------------ efectos
func _build_fx() -> void:
	# estrellas que titilan, solo dentro de los ojos de buey
	for i in 30:
		var port := Vector3(860, 390, 200) if i < 23 else Vector3(1270, 290, 78)
		var p := Vector2(port.x, port.y) + Vector2.from_angle(randf() * TAU) * sqrt(randf()) * port.z
		var st := Sprite2D.new()
		st.texture = load("res://assets/art/comun/chispa.svg")
		st.position = p
		st.scale = Vector2.ONE * randf_range(0.18, 0.4)
		%Estrellas.add_child(st)
		var tw := create_tween().set_loops()
		tw.tween_interval(randf() * 2.0)
		tw.tween_property(st, "modulate:a", 0.15, randf_range(0.6, 1.6)).set_trans(Tween.TRANS_SINE)
		tw.tween_property(st, "modulate:a", 1.0, randf_range(0.6, 1.6)).set_trans(Tween.TRANS_SINE)
	# burbujas del tarro
	var idle := _bubbles(4, false)
	idle.emitting = true
	_bubbles_burst = _bubbles(18, true)
	# polvo en el cono de luz
	var dust := CPUParticles2D.new()
	dust.position = Vector2(1130, 640)
	dust.texture = load("res://assets/art/comun/brillo.svg")
	var add := CanvasItemMaterial.new()
	add.blend_mode = CanvasItemMaterial.BLEND_MODE_ADD
	dust.material = add
	dust.amount = 36
	dust.lifetime = 7.0
	dust.preprocess = 7.0
	dust.emission_shape = CPUParticles2D.EMISSION_SHAPE_RECTANGLE
	dust.emission_rect_extents = Vector2(230, 260)
	dust.spread = 180.0
	dust.gravity = Vector2(0, 3)
	dust.initial_velocity_min = 4.0
	dust.initial_velocity_max = 14.0
	dust.scale_amount_min = 0.05
	dust.scale_amount_max = 0.12
	var g := Gradient.new()
	g.set_color(0, Color(1, 0.9, 0.6, 0))
	g.set_color(1, Color(1, 0.9, 0.6, 0))
	g.add_point(0.5, Color(1, 0.9, 0.6, 0.5))
	dust.color_ramp = g
	%Lampara.add_sibling(dust)


func _bubbles(amount: int, burst: bool) -> CPUParticles2D:
	var p := CPUParticles2D.new()
	p.position = Vector2(0, -110)
	p.texture = load("res://assets/art/comun/anillo.svg")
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
	tarro.add_child(p)
	tarro.move_child(p, 2)
	return p


func _sparkles(pos: Vector2, amount := 24) -> void:
	var p := CPUParticles2D.new()
	p.position = pos
	p.texture = load("res://assets/art/comun/chispa.svg")
	p.one_shot = true
	p.explosiveness = 0.9
	p.amount = amount
	p.lifetime = 1.2
	p.spread = 180.0
	p.initial_velocity_min = 80.0
	p.initial_velocity_max = 260.0
	p.gravity = Vector2(0, 260)
	p.scale_amount_min = 0.25
	p.scale_amount_max = 0.5
	var g := Gradient.new()
	g.set_color(0, Color(1, 0.45, 0.4))
	g.set_color(1, Color(0.6, 0.55, 1))
	g.add_point(0.5, Color(1, 0.9, 0.4))
	p.color_initial_ramp = g
	add_child(p)
	p.emitting = true
	p.finished.connect(p.queue_free)


func _process(delta: float) -> void:
	super._process(delta)
	var t := Time.get_ticks_msec() / 1000.0
	%Planeta.position = Vector2(800 + sin(t * 0.05) * 30.0, 430 + cos(t * 0.04) * 12.0)
	%PantallaOnda.scale.y = 1.0 + 0.18 * sin(t * 5.0)
	if not _blub_busy:
		var sad := not _f("p1_revelacion")
		blub.position.y = BLUB_Y + sin(t * (1.0 if sad else 1.7)) * (2.0 if sad else 4.0)
		blub.rotation = lerpf(blub.rotation, -0.12 if sad else 0.0, delta * 3.0)
	if Audio.is_music_playing(RADIO_SONG):
		%Radio.scale = Vector2.ONE * (1.0 + 0.04 * absf(sin(t * TAU)))
	else:
		%Radio.scale = %Radio.scale.lerp(Vector2.ONE, delta * 8.0)


# --------------------------------------------------------------- entrada
func enter() -> void:
	if _f("p1_intro_vista"):
		return
	await player.stretch()
	await say("P1_PUENTE_BUENOS_DIAS")
	await _blub_sigh()
	player.face_towards(tarro.global_position.x)
	await say("P1_PUENTE_BLUB_TRISTE")
	await say("P1_PUENTE_QUE_MIRA")
	GameState.set_flag("p1_intro_vista")
	progress()


func interact(h: Hotspot) -> void:
	match h.name:
		"Perchero":
			await _perchero()
		"Telescopio":
			await _telescopio()
		"Blub":
			await _blub()
		"Consola":
			await _consola()
		"Radio":
			await _radio()
		"Puerta":
			await _puerta()
		"Trampilla":
			await _trampilla()
		"OjoBuey", "OjoBueyPeque":
			await _ojo_buey(h.name == "OjoBueyPeque")
		"Lampara":
			await _lampara()


func _say_once(key: String) -> void:
	if _said.has(key):
		return
	_said[key] = true
	await say(key)


# ------------------------------------------------------------- puzle 1
func _perchero() -> void:
	if not _f("p1_trapo_cogido"):
		await player.reach("alto", 0.1)
		player.lower_arms()
		await pick_up("trapo", %Trapo)
		GameState.set_flag("p1_trapo_cogido")
		progress()
		await say("P1_PUENTE_TRAPO")
		return
	Audio.sfx("creak", -12.0)
	var tw := create_tween()
	for a in [0.06, -0.05, 0.03, 0.0]:
		tw.tween_property(%Perchero, "rotation", a, 0.12)
	await _say_once("P1_PUENTE_BUFANDA")


func _telescopio() -> void:
	if not _f("p1_telescopio_limpio"):
		if not GameState.has_item("trapo"):
			await say("P1_PUENTE_TELESCOPIO_SUCIO")
			await player.think(Items.icon("trapo"))
			return
		player.hold(Items.icon("trapo"))
		await player.reach("medio", 0.0)
		for i in 3:
			Audio.sfx("tap", -6.0, 0.2)
		await player.rub(3)
		player.hold(null)
		GameState.remove_item("trapo")
		var tw := create_tween()
		tw.tween_property(%Mancha, "modulate:a", 0.0, 0.4)
		await tw.finished
		%Mancha.visible = false
		Audio.sfx("sparkle", -4.0)
		await player.lower_arms()
		GameState.set_flag("p1_telescopio_limpio")
		progress()
		await say("P1_PUENTE_LIMPIO")
	await _mirar_telescopio()


func _mirar_telescopio() -> void:
	var first := not _f("p1_revelacion")
	await player.reach("medio", 0.0)
	await _show_view(true)
	Audio.sfx("magia", -4.0)
	if not first:
		await say("P1_PUENTE_TELESCOPIO_OTRA")
		await _show_view(false)
		await player.lower_arms()
		return
	await say("P1_PUENTE_REVELACION")
	await _show_view(false)
	await player.lower_arms()
	player.face_towards(tarro.global_position.x)
	await say("P1_PUENTE_ECHA_DE_MENOS")
	await _blub_sigh()
	await say("P1_PUENTE_DECISION")
	blub.texture = load(BLUB_FELIZ)
	Audio.sfx("giggle", -3.0)
	_bubbles_burst.restart()
	_blub_bounce(2)
	GameState.set_flag("p1_revelacion")
	GameState.add_album("p1_revelacion")
	progress()
	await player.celebrate()


func _show_view(on: bool) -> void:
	if _view == null:
		var layer := CanvasLayer.new()
		layer.layer = 8
		add_child(layer)
		_view = Sprite2D.new()
		_view.texture = load("res://assets/art/parte1/vista_telescopio.svg")
		_view.position = Vector2(960, 540)
		_view.modulate.a = 0.0
		layer.add_child(_view)
	var tw := create_tween().set_parallel(true)
	tw.tween_property(_view, "modulate:a", 1.0 if on else 0.0, 0.5)
	_view.scale = Vector2(0.9, 0.9) if on else _view.scale
	tw.tween_property(_view, "scale", Vector2.ONE if on else Vector2(1.05, 1.05), 0.6).set_trans(Tween.TRANS_SINE)
	await tw.finished


# ------------------------------------------------------------- puzle 2
func _blub() -> void:
	if not _f("p1_revelacion"):
		await _blub_sigh()
		await say("P1_PUENTE_BLUB_NO_JUEGA")
		return
	if _f("p1_rumbo_puesto"):
		Audio.sfx("giggle", -4.0, 0.1)
		_bubbles_burst.restart()
		await _blub_bounce(2)
		return
	if not _f("p1_codigo_visto"):
		await say("P1_PUENTE_CODIGO")
	await _show_sequence(0.75)
	if not _f("p1_codigo_visto"):
		GameState.set_flag("p1_codigo_visto")
		progress()


func _show_sequence(step: float) -> void:
	_blub_busy = true
	var glow: Sprite2D = %BrilloBlub
	var glyph: Sprite2D = %Glifo
	for i in SEQ:
		glow.modulate = Color(COLORS[i], 0.9)
		glow.visible = true
		glyph.texture = load("res://assets/art/comun/glifo_%s.svg" % GLYPHS[i])
		glyph.modulate = COLORS[i].lightened(0.15)
		glyph.visible = true
		glyph.scale = Vector2.ZERO
		create_tween().tween_property(glyph, "scale", Vector2.ONE, 0.2).set_trans(Tween.TRANS_BACK)
		Audio.sfx("beep%d" % (i + 1), -4.0)
		var tw := create_tween()
		tw.tween_property(blub, "position:y", BLUB_Y - 14.0, step * 0.3).set_trans(Tween.TRANS_QUAD)
		tw.tween_property(blub, "position:y", BLUB_Y, step * 0.3).set_trans(Tween.TRANS_QUAD)
		await get_tree().create_timer(step, false).timeout
		glow.visible = false
		glyph.visible = false
		await get_tree().create_timer(step * 0.35, false).timeout
	_blub_busy = false


func _consola() -> void:
	if _f("p1_rumbo_puesto"):
		await say("P1_PUENTE_RUMBO_LISTO" if _has_power() else "P1_PUENTE_SIN_ENERGIA")
		return
	if not _f("p1_codigo_visto"):
		await _say_once("P1_PUENTE_CONSOLA")
	await player.reach("medio", 0.0)
	await _open_console()
	player.lower_arms()
	match _console_result:
		"mal":
			Audio.sfx("error", -2.0)
			Hints.wrong()
			player.face_towards(tarro.global_position.x)
			await say("P1_PUENTE_CODIGO_MAL")
			await _show_sequence(1.1)
		"ok":
			await _rumbo_puesto()


func _open_console() -> void:
	_entered.clear()
	_console_result = ""
	_console_buttons.clear()
	_console_layer = CanvasLayer.new()
	_console_layer.layer = 6
	add_child(_console_layer)
	var root := Control.new()
	root.set_anchors_preset(Control.PRESET_FULL_RECT)
	root.mouse_filter = Control.MOUSE_FILTER_STOP
	root.gui_input.connect(func(e: InputEvent):
		if e is InputEventMouseButton and e.pressed and e.button_index == MOUSE_BUTTON_LEFT:
			_close_console())
	_console_layer.add_child(root)
	var dim := ColorRect.new()
	dim.color = Color(0, 0, 0, 0.55)
	dim.set_anchors_preset(Control.PRESET_FULL_RECT)
	dim.mouse_filter = Control.MOUSE_FILTER_IGNORE
	root.add_child(dim)
	var panel := TextureRect.new()
	panel.texture = load("res://assets/art/comun/consola_cerca.svg")
	panel.position = Vector2(340, 340)
	panel.pivot_offset = Vector2(620, 210)
	panel.mouse_filter = Control.MOUSE_FILTER_STOP
	root.add_child(panel)
	for i in 5:
		var b := TextureButton.new()
		b.texture_normal = load("res://assets/art/comun/boton_grande.svg")
		b.position = Vector2(48 + i * 238, 145)
		b.pivot_offset = Vector2(95, 65)
		b.self_modulate = COLORS[i].darkened(0.2)
		b.mouse_default_cursor_shape = Control.CURSOR_POINTING_HAND
		var gl := TextureRect.new()
		gl.texture = load("res://assets/art/comun/glifo_%s.svg" % GLYPHS[i])
		gl.position = Vector2(55, 22)
		gl.mouse_filter = Control.MOUSE_FILTER_IGNORE
		b.add_child(gl)
		b.pressed.connect(_press.bind(i))
		panel.add_child(b)
		_console_buttons.append(b)
	var close := TextureButton.new()
	close.texture_normal = load("res://assets/art/comun/cerrar.svg")
	close.position = Vector2(1520, 250)
	close.mouse_default_cursor_shape = Control.CURSOR_POINTING_HAND
	close.pressed.connect(_close_console)
	root.add_child(close)
	root.modulate.a = 0.0
	panel.scale = Vector2(0.85, 0.85)
	var tw := create_tween().set_parallel(true)
	tw.tween_property(root, "modulate:a", 1.0, 0.2)
	tw.tween_property(panel, "scale", Vector2.ONE, 0.25).set_trans(Tween.TRANS_BACK).set_ease(Tween.EASE_OUT)
	await _console_closed


func _close_console() -> void:
	if _console_layer == null:
		return
	_console_layer.queue_free()
	_console_layer = null
	_console_closed.emit()


func _press(i: int) -> void:
	if _console_layer == null or _console_result != "":
		return
	Audio.sfx("beep%d" % (i + 1), -4.0)
	var b := _console_buttons[i]
	b.self_modulate = COLORS[i].lightened(0.3)
	b.scale = Vector2(0.9, 0.9)
	var tw := create_tween().set_parallel(true)
	tw.tween_property(b, "self_modulate", COLORS[i].darkened(0.2), 0.5)
	tw.tween_property(b, "scale", Vector2.ONE, 0.25).set_trans(Tween.TRANS_BACK)
	var wb := %Botones.get_child(i) as Sprite2D
	wb.modulate = COLORS[i].lightened(0.25)
	create_tween().tween_property(wb, "modulate", COLORS[i].darkened(0.45), 0.8)
	if not _f("p1_codigo_visto"):
		return  # aún es un juguete: solo suena
	_entered.append(i)
	var n := _entered.size()
	if _entered[n - 1] != SEQ[n - 1]:
		_console_result = "mal"
	elif n == SEQ.size():
		_console_result = "ok"
	if _console_result != "":
		await get_tree().create_timer(0.45, false).timeout
		_close_console()


func _rumbo_puesto() -> void:
	Audio.sfx("happy", -3.0)
	%PantallaOnda.visible = false
	%PantallaFeliz.visible = true
	var ruta: Sprite2D = %Ruta
	ruta.modulate.a = 0.0
	ruta.visible = true
	create_tween().tween_property(ruta, "modulate:a", 1.0, 1.2)
	_sparkles(Vector2(1665, 310))
	player.face_towards(1665.0)
	await say("P1_PUENTE_RUTA")
	await get_tree().create_timer(0.3, false).timeout
	Audio.sfx("apagon", -2.0)
	Audio.stop_music(0.8)
	_set_power(false, true)
	await get_tree().create_timer(1.3, false).timeout
	await say("P1_PUENTE_SIN_ENERGIA")
	await say("P1_PUENTE_BUSCAR_TUERCA")
	GameState.set_flag("p1_rumbo_puesto")
	GameState.add_album("p1_ruta")
	progress()
	hotspot("Puerta").pulse()


# --------------------------------------------------------------- salidas
func _puerta() -> void:
	if not _f("p1_rumbo_puesto"):
		await player.shake_head()
		await say("P1_PUENTE_AUN_NO_RUMBO" if _f("p1_revelacion") else "P1_PUENTE_AUN_NO")
		return
	Audio.sfx("puerta", -2.0)
	var tw := create_tween()
	tw.tween_property(%Puerta, "scale:x", 0.15, 0.35).set_trans(Tween.TRANS_QUAD)
	companion_free = false
	if companion:
		companion.walk_to(Vector2(280, 925))
	await player.walk_to(Vector2(160, 905))
	Scenes.change_to(MAQUINAS, "DesdePuente")


func _trampilla() -> void:
	if not _f("p1_rumbo_puesto"):
		await player.shake_head()
		await say("P1_PUENTE_AUN_NO_RUMBO" if _f("p1_revelacion") else "P1_PUENTE_AUN_NO")
		return
	Audio.sfx("puerta", -4.0)
	companion_free = false
	var tw := create_tween()
	tw.tween_property(player, "position", Vector2(1580, 990), 0.3)
	tw.tween_property(player, "position:y", 1120.0, 0.6).set_trans(Tween.TRANS_QUAD).set_ease(Tween.EASE_IN)
	tw.parallel().tween_property(player, "modulate:a", 0.0, 0.6)
	await tw.finished
	Scenes.change_to(INVERNADERO, "DesdePuente")


# -------------------------------------------------------------- juguetes
func _radio() -> void:
	if Audio.is_music_playing(RADIO_SONG):
		Audio.stop_music()
		Audio.sfx("tap", -6.0)
		return
	Audio.music(RADIO_SONG, -6.0)
	await _say_once("P1_PUENTE_RADIO")
	if _f("p1_revelacion"):
		_blub_bounce(5)
	await player.dance(4.0)


func _ojo_buey(small: bool) -> void:
	player.look_up(true)
	if _f("p1_revelacion") and not small and not _said.has("P1_PUENTE_PLANETA_LEJOS"):
		var tw := create_tween()
		tw.tween_property(%PlanetaBlub, "scale", Vector2(1.4, 1.4), 0.3).set_trans(Tween.TRANS_BACK)
		tw.tween_property(%PlanetaBlub, "scale", Vector2.ONE, 0.3)
		await _say_once("P1_PUENTE_PLANETA_LEJOS")
	else:
		await _comet(small)
		await _say_once("P1_PUENTE_COMETA")
	player.look_up(false)


func _comet(small: bool) -> void:
	var from := Vector2(1150, 200) if small else Vector2(560, 180)
	var to := Vector2(1400, 380) if small else Vector2(1200, 560)
	var c: Sprite2D = %Cometa
	c.position = from
	c.rotation = (to - from).angle()
	c.visible = true
	Audio.sfx("whoosh", -3.0)
	var tw := create_tween()
	tw.tween_property(c, "position", to, 1.2 if small else 1.5).set_trans(Tween.TRANS_SINE)
	await tw.finished
	c.visible = false
	Audio.sfx("sparkle", -8.0)


func _lampara() -> void:
	if _lamp_swinging:
		return
	_lamp_swinging = true
	Audio.sfx("creak", -6.0)
	var tw := create_tween()
	for a in [0.32, -0.26, 0.19, -0.12, 0.06, 0.0]:
		tw.tween_property(%Lampara, "rotation", a, 0.45).set_trans(Tween.TRANS_SINE).set_ease(Tween.EASE_IN_OUT)
	await tw.finished
	_lamp_swinging = false


# ------------------------------------------------------------------ Blub
func _blub_sigh() -> void:
	_blub_busy = true
	Audio.sfx("suspiro", -4.0)
	var tw := create_tween()
	tw.tween_property(blub, "scale", Vector2(1.05, 0.82), 0.4).set_trans(Tween.TRANS_SINE)
	tw.tween_property(blub, "scale", Vector2(0.95, 0.95), 0.5).set_trans(Tween.TRANS_SINE)
	await tw.finished
	_blub_busy = false


func _blub_bounce(times: int) -> void:
	_blub_busy = true
	for i in times:
		Audio.sfx("boing", -12.0, 0.15)
		var tw := create_tween()
		tw.tween_property(blub, "scale", Vector2(1.15, 0.8), 0.09)
		tw.tween_property(blub, "scale", Vector2(0.82, 1.15), 0.1)
		tw.parallel().tween_property(blub, "position:y", BLUB_Y - 24.0, 0.14).set_trans(Tween.TRANS_QUAD)
		tw.tween_property(blub, "position:y", BLUB_Y, 0.14).set_trans(Tween.TRANS_QUAD)
		tw.parallel().tween_property(blub, "scale", Vector2(0.95, 0.95), 0.14)
		await tw.finished
	_blub_busy = false


## Blub señala con las antenas (pistas de nivel 3).
func _blub_points(x: float) -> void:
	_blub_busy = true
	_bubbles_burst.restart()
	Audio.sfx("bubble", -6.0)
	var dir := signf(x - tarro.global_position.x)
	var tw := create_tween()
	tw.tween_property(blub, "rotation", 0.4 * dir, 0.25).set_trans(Tween.TRANS_BACK)
	tw.tween_interval(0.9)
	tw.tween_property(blub, "rotation", 0.0, 0.3)
	await tw.finished
	_blub_busy = false


# ---------------------------------------------------------------- pistas
func _hint_state() -> String:
	if not _f("p1_telescopio_limpio"):
		return "limpiar" if GameState.has_item("trapo") else "trapo"
	if not _f("p1_revelacion"):
		return "mirar"
	if not _f("p1_codigo_visto"):
		return "codigo"
	if not _f("p1_rumbo_puesto"):
		return "consola"
	if not _f("p1_motor_en_marcha"):
		return "puerta"
	return "escotilla"


func hint(level: int) -> void:
	if busy or Dialogue.active:
		return
	busy = true
	var state := _hint_state()
	var spot: String = {"trapo": "Telescopio", "limpiar": "Telescopio", "mirar": "Telescopio",
			"codigo": "Blub", "consola": "Consola", "puerta": "Puerta", "escotilla": "Trampilla"}[state]
	match level:
		1:
			await hotspot(spot).pulse()
		2:
			var icons := {"trapo": Items.icon("trapo"),
					"limpiar": load("res://assets/art/parte1/telescopio.svg"),
					"mirar": load("res://assets/art/parte1/telescopio.svg"),
					"codigo": load("res://assets/art/comun/icono_blub_colores.svg"),
					"consola": load("res://assets/art/comun/icono_blub_colores.svg"),
					"puerta": load("res://assets/art/personajes/tuerca/cabeza.svg"),
					"escotilla": Items.icon("frutas")}
			var keys := {"trapo": "P1_PUENTE_PISTA_TRAPO", "limpiar": "P1_PUENTE_PISTA_LIMPIAR",
					"mirar": "P1_PUENTE_PISTA_MIRAR", "codigo": "P1_PUENTE_PISTA_CODIGO",
					"consola": "P1_PUENTE_PISTA_CONSOLA", "puerta": "P1_PUENTE_BUSCAR_TUERCA",
					"escotilla": "P1_MAQUINAS_A_INVERNADERO" if not _f("p1_frutas_cogidas")
							else "P1_INVERNADERO_PISTA_PALANCAS"}
			player.think(icons[state], 4.0)
			await say(keys[state])
		3:
			match state:
				"trapo":
					hotspot("Perchero").pulse()
					await _blub_points(%Perchero.global_position.x)
				"codigo", "consola":
					hotspot(spot).pulse()
					await _show_sequence(1.1)
				_:
					hotspot(spot).pulse()
					if companion:
						companion_free = false
						await companion.point(hotspot(spot).global_position.x)
						companion_free = true
					else:
						await _blub_points(hotspot(spot).global_position.x)
	busy = false


# ------------------------------------------------------------------ demo
## Paso propio: "consola:0-1-3" abre la consola y pulsa esos botones.
func demo_step(step: String) -> bool:
	if not step.begins_with("consola:"):
		return false
	activate(hotspot("Consola"))
	while _console_layer == null:
		await get_tree().process_frame
	await get_tree().create_timer(0.4, false).timeout
	for s in step.get_slice(":", 1).split("-", false):
		_press(int(s))
		await get_tree().create_timer(0.35, false).timeout
	if step.ends_with(":"):
		await get_tree().create_timer(30.0, false).timeout  # deja la consola abierta (capturas)
	if _console_layer:
		_close_console()
	while busy:
		await get_tree().process_frame
	return true


## La radio solo suena en el puente: al salir de la sala se apaga.
func _exit_tree() -> void:
	super._exit_tree()
	if Audio.is_music_playing(RADIO_SONG):
		Audio.stop_music(0.3)
