extends CanvasLayer
## Diálogos: voz + subtítulo con el retrato de quien habla.
##
##   await Dialogue.say("DUNA", "P1_PUENTE_BUENOS_DIAS")
##
## Si existe assets/voz/<idioma>/<CLAVE>.ogg se reproduce y la frase dura lo que dura
## la voz; si no, dura un tiempo proporcional a su longitud. Tocar el subtítulo repite
## la frase; tocar en cualquier otro sitio la adelanta.

signal line_started(speaker: String, key: String)
signal line_finished(speaker: String, key: String)

const PORTRAITS := {
	"DUNA": "res://assets/art/personajes/retratos/retrato_duna.svg",
	"BLUB": "res://assets/art/personajes/retratos/retrato_blub.svg",
	"TUERCA": "res://assets/art/personajes/retratos/retrato_tuerca.svg",
}
const INK := Color("2b1d15")

## Multiplicador de velocidad (las demos automáticas lo suben).
var speed := 1.0
var active := false

var _blocker: Control
var _panel: PanelContainer
var _portrait: TextureRect
var _label: Label
var _voice: AudioStreamPlayer
var _skip := false
var _restart := false
var _warned := {}
## Cambia con stop(): las frases que esperaban turno ya no se dicen.
var _generation := 0


func _ready() -> void:
	layer = 20
	_blocker = Control.new()
	_blocker.set_anchors_preset(Control.PRESET_FULL_RECT)
	_blocker.mouse_filter = Control.MOUSE_FILTER_STOP
	_blocker.visible = false
	_blocker.gui_input.connect(_on_blocker_input)
	add_child(_blocker)

	_panel = PanelContainer.new()
	var sb := StyleBoxFlat.new()
	sb.bg_color = Color(0.95, 0.89, 0.74, 0.94)
	sb.border_color = INK
	sb.set_border_width_all(5)
	sb.set_corner_radius_all(26)
	sb.content_margin_left = 22
	sb.content_margin_right = 36
	sb.content_margin_top = 16
	sb.content_margin_bottom = 16
	sb.shadow_color = Color(0, 0, 0, 0.35)
	sb.shadow_size = 10
	_panel.add_theme_stylebox_override("panel", sb)
	_panel.mouse_filter = Control.MOUSE_FILTER_IGNORE
	_blocker.add_child(_panel)

	var row := HBoxContainer.new()
	row.add_theme_constant_override("separation", 26)
	row.mouse_filter = Control.MOUSE_FILTER_IGNORE
	_panel.add_child(row)
	_portrait = TextureRect.new()
	_portrait.custom_minimum_size = Vector2(130, 130)
	_portrait.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
	_portrait.stretch_mode = TextureRect.STRETCH_KEEP_ASPECT_CENTERED
	_portrait.size_flags_vertical = Control.SIZE_SHRINK_CENTER
	_portrait.mouse_filter = Control.MOUSE_FILTER_IGNORE
	row.add_child(_portrait)
	_label = Label.new()
	_label.custom_minimum_size = Vector2(980, 0)
	_label.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	_label.vertical_alignment = VERTICAL_ALIGNMENT_CENTER
	_label.size_flags_vertical = Control.SIZE_SHRINK_CENTER
	_label.add_theme_font_size_override("font_size", 50)
	_label.add_theme_color_override("font_color", INK)
	_label.mouse_filter = Control.MOUSE_FILTER_IGNORE
	row.add_child(_label)

	_voice = AudioStreamPlayer.new()
	_voice.bus = &"Voz"
	add_child(_voice)


func say(speaker: String, key: String) -> void:
	var gen := _generation
	while active:  # una frase cada vez
		await line_finished
	if gen != _generation:
		return
	active = true
	var text := tr(key)
	_label.text = text
	_portrait.texture = load(PORTRAITS[speaker]) if PORTRAITS.has(speaker) else null
	_portrait.visible = _portrait.texture != null
	_panel.visible = Settings.subtitles
	_blocker.visible = true
	_layout()

	var voice := _voice_stream(key)
	var duration := clampf(1.0 + text.length() * 0.06, 1.8, 8.0)
	if voice:
		_voice.stream = voice
		duration = voice.get_length() + 0.3
	Audio.duck(true)
	line_started.emit(speaker, key)
	_pop_in()
	_skip = false
	_restart = true
	var t := 0.0
	while not _skip:
		if _restart:
			_restart = false
			t = 0.0
			if voice:
				_voice.play()
		await get_tree().process_frame
		if not get_tree().paused:  # con el menú de pausa abierto la frase espera
			t += get_process_delta_time() * speed
		if t >= duration:
			break
	_voice.stop()
	_blocker.visible = false
	Audio.duck(false)
	active = false
	line_finished.emit(speaker, key)


## Corta la frase actual y descarta las que esperaban (al salir al menú a mitad de escena).
func stop() -> void:
	_generation += 1
	_skip = true


func _voice_stream(key: String) -> AudioStream:
	var lang := TranslationServer.get_locale().substr(0, 2)
	var path := "res://assets/voz/%s/%s.ogg" % [lang, key]
	if ResourceLoader.exists(path):
		return load(path)
	if not _warned.has(key):
		_warned[key] = true
		print_verbose("Falta la voz de " + key)
	return null


func _layout() -> void:
	_panel.reset_size()
	await get_tree().process_frame
	var vp := Vector2(1920, 1080)
	_panel.position = Vector2((vp.x - _panel.size.x) / 2.0, vp.y - _panel.size.y - 40)
	_panel.pivot_offset = _panel.size / 2.0


func _pop_in() -> void:
	_panel.scale = Vector2(0.9, 0.9)
	_panel.modulate.a = 0.0
	var tw := create_tween().set_parallel(true)
	tw.tween_property(_panel, "scale", Vector2.ONE, 0.18).set_trans(Tween.TRANS_BACK).set_ease(Tween.EASE_OUT)
	tw.tween_property(_panel, "modulate:a", 1.0, 0.12)


func _on_blocker_input(event: InputEvent) -> void:
	if event is InputEventMouseButton and event.pressed and event.button_index == MOUSE_BUTTON_LEFT:
		if _panel.visible and _panel.get_global_rect().has_point(event.position):
			_restart = true
		else:
			_skip = true
