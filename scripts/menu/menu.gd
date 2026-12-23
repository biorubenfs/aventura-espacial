extends Node2D
## Menú principal: un botón grande para jugar (continúa la partida si la hay) y, para
## adultos, las opciones tras mantener pulsado el engranaje 3 segundos.

const FIRST_SCENARIO := "res://scenes/parte1/puente.tscn"
const HOLD_TIME := 3.0
const INK := Color("2b1d15")

@onready var ui: CanvasLayer = $UI
@onready var play: TextureButton = $UI/Jugar
@onready var gear: TextureButton = $UI/Opciones
@onready var options: PanelContainer = $UI/Panel

var _holding := false
var _held := 0.0


func _ready() -> void:
	Input.set_custom_mouse_cursor(load("res://assets/art/comun/cursor.svg"), Input.CURSOR_ARROW, Vector2(6, 4))
	Input.set_custom_mouse_cursor(load("res://assets/art/comun/cursor_activo.svg"),
			Input.CURSOR_POINTING_HAND, Vector2(6, 4))
	Audio.ambient("hum", -18.0)
	play.pressed.connect(_on_play)
	gear.button_down.connect(func(): _holding = true)
	gear.button_up.connect(func(): _holding = false)
	_build_options()
	options.visible = false
	var tw := create_tween().set_loops()
	tw.tween_property(play, "scale", Vector2(1.06, 1.06), 0.8).set_trans(Tween.TRANS_SINE)
	tw.tween_property(play, "scale", Vector2.ONE, 0.8).set_trans(Tween.TRANS_SINE)
	for a in OS.get_cmdline_user_args():
		if a.begins_with("--shot="):
			await get_tree().create_timer(1.5).timeout
			await RenderingServer.frame_post_draw
			get_viewport().get_texture().get_image().save_png(a.trim_prefix("--shot="))
			get_tree().quit()


func _process(delta: float) -> void:
	if _holding and not options.visible:
		_held += delta
		gear.rotation += delta * 2.0
		if _held >= HOLD_TIME:
			_holding = false
			options.visible = true
	elif not _holding:
		_held = 0.0
		gear.rotation = lerpf(gear.rotation, 0.0, delta * 6.0)


func _on_play() -> void:
	Audio.sfx("happy", -6.0)
	var target := FIRST_SCENARIO
	if GameState.load_game() and GameState.scenario != "" and ResourceLoader.exists(GameState.scenario):
		target = GameState.scenario
	else:
		GameState.new_game()
	Scenes.change_to(target)


func _build_options() -> void:
	var sb := StyleBoxFlat.new()
	sb.bg_color = Color(0.95, 0.89, 0.74, 0.97)
	sb.border_color = INK
	sb.set_border_width_all(5)
	sb.set_corner_radius_all(24)
	sb.set_content_margin_all(36)
	options.add_theme_stylebox_override("panel", sb)
	var col := VBoxContainer.new()
	col.add_theme_constant_override("separation", 18)
	options.add_child(col)
	col.add_child(_label(tr("COMUN_OPCIONES"), 52))
	for bus in Settings.BUSES:
		var row := HBoxContainer.new()
		row.add_theme_constant_override("separation", 24)
		var l := _label(tr("COMUN_VOLUMEN_" + bus.to_upper()), 36)
		l.custom_minimum_size.x = 300
		row.add_child(l)
		var s := HSlider.new()
		s.min_value = 0.0
		s.max_value = 1.0
		s.step = 0.05
		s.value = Settings.volumes[bus]
		s.custom_minimum_size = Vector2(420, 40)
		s.value_changed.connect(func(v: float): Settings.set_volume(bus, v))
		row.add_child(s)
		col.add_child(row)
	var sub := CheckButton.new()
	sub.text = tr("COMUN_SUBTITULOS")
	sub.button_pressed = Settings.subtitles
	sub.add_theme_color_override("font_color", INK)
	sub.add_theme_color_override("font_pressed_color", INK)
	sub.add_theme_color_override("font_hover_color", INK)
	sub.toggled.connect(Settings.set_subtitles)
	col.add_child(sub)
	var row2 := HBoxContainer.new()
	row2.add_theme_constant_override("separation", 30)
	var reset := Button.new()
	reset.text = tr("COMUN_NUEVA_PARTIDA")
	reset.pressed.connect(func():
		GameState.delete_save()
		GameState.new_game()
		reset.text = tr("COMUN_PARTIDA_BORRADA"))
	row2.add_child(reset)
	var back := Button.new()
	back.text = tr("COMUN_VOLVER")
	back.pressed.connect(func(): options.visible = false)
	row2.add_child(back)
	col.add_child(row2)


func _label(text: String, size: int) -> Label:
	var l := Label.new()
	l.text = text
	l.add_theme_font_size_override("font_size", size)
	l.add_theme_color_override("font_color", INK)
	return l
