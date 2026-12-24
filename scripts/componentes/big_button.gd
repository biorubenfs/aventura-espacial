class_name BigButton
extends Button
## Botón grande de menú: un dibujo redondo y, debajo, su palabra.
## Se entiende sin leer (el dibujo) y acompaña a quien empieza a leer (la palabra).
## En una escena basta con fijar `picture`, `key` (clave de textos.csv) y los tamaños.

const INK := Color("2b1d15")
const CREAM := Color(1, 0.94, 0.78)
const FONT := preload("res://assets/fuentes/Andika-Bold.ttf")

@export var picture: Texture2D:
	set(v):
		picture = v
		if _picture:
			_picture.texture = v
## Clave de textos.csv de la palabra que va debajo del dibujo.
@export var key := "":
	set(v):
		key = v
		if _label:
			_label.text = v
## Lado del dibujo, en píxeles.
@export var icon_size := 200
@export var font_size := 44
## Late suavemente para llamar la atención (el botón principal).
@export var pulse := false
## Palabra en tinta oscura (sobre papel) en vez de clara con contorno (sobre el escenario).
@export var ink := false

var _picture: TextureRect
var _label: Label
var _tw: Tween


static func make(texture: Texture2D, text_key: String, size := 200, text_size := 44,
		on_paper := false) -> BigButton:
	var b := BigButton.new()
	b.picture = texture
	b.key = text_key
	b.icon_size = size
	b.font_size = text_size
	b.ink = on_paper
	return b


func _init() -> void:
	flat = true
	focus_mode = FOCUS_NONE
	mouse_default_cursor_shape = CURSOR_POINTING_HAND
	for st in ["normal", "hover", "pressed", "hover_pressed", "focus", "disabled"]:
		add_theme_stylebox_override(st, StyleBoxEmpty.new())


func _ready() -> void:
	var box := VBoxContainer.new()
	box.add_theme_constant_override("separation", -int(font_size * 0.25))
	box.mouse_filter = MOUSE_FILTER_IGNORE
	add_child(box)
	_picture = TextureRect.new()
	_picture.texture = picture
	_picture.custom_minimum_size = Vector2(icon_size, icon_size)
	_picture.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
	_picture.stretch_mode = TextureRect.STRETCH_KEEP_ASPECT_CENTERED
	_picture.mouse_filter = MOUSE_FILTER_IGNORE
	box.add_child(_picture)
	_label = Label.new()
	_label.text = key
	_label.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	_label.mouse_filter = MOUSE_FILTER_IGNORE
	_label.add_theme_font_override("font", FONT)
	_label.add_theme_font_size_override("font_size", font_size)
	_label.add_theme_color_override("font_color", INK if ink else CREAM)
	if not ink:
		_label.add_theme_color_override("font_outline_color", INK)
		_label.add_theme_constant_override("outline_size", int(font_size * 0.32))
	box.add_child(_label)
	custom_minimum_size = custom_minimum_size.max(box.get_combined_minimum_size())
	box.set_anchors_and_offsets_preset(PRESET_FULL_RECT)
	box.alignment = BoxContainer.ALIGNMENT_CENTER

	resized.connect(func(): pivot_offset = size / 2.0)
	pivot_offset = size / 2.0
	button_down.connect(func(): Audio.sfx("tap", -6.0))
	if pulse:
		var tw := create_tween().set_loops()
		tw.tween_property(self, "scale", Vector2(1.06, 1.06), 0.8).set_trans(Tween.TRANS_SINE)
		tw.tween_property(self, "scale", Vector2.ONE, 0.8).set_trans(Tween.TRANS_SINE)
	else:
		mouse_entered.connect(_grow.bind(1.08))
		mouse_exited.connect(_grow.bind(1.0))


func _grow(to: float) -> void:
	if _tw:
		_tw.kill()
	_tw = create_tween()
	_tw.tween_property(self, "scale", Vector2(to, to), 0.12).set_trans(Tween.TRANS_SINE)
