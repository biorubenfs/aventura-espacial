class_name InventoryBar
extends CanvasLayer
## Inventario arriba a la izquierda: solo se ven los huecos ocupados.
## Tocar un objeto hace que Duna lo describa.

signal item_pressed(id: String)

const START := Vector2(40, 40)
const STEP := 150.0
const SLOT := Vector2(150, 150)

var _box: Control


func _ready() -> void:
	layer = 10
	_box = Control.new()
	_box.mouse_filter = Control.MOUSE_FILTER_IGNORE
	add_child(_box)
	GameState.inventory_changed.connect(refresh)
	refresh()


func slot_center(index: int) -> Vector2:
	return START + Vector2(STEP * index, 0) + SLOT / 2.0


func refresh() -> void:
	for c in _box.get_children():
		c.queue_free()
	for i in GameState.inventory.size():
		var id: String = GameState.inventory[i]
		var b := TextureButton.new()
		b.texture_normal = load("res://assets/art/comun/hueco_inventario.svg")
		b.position = START + Vector2(STEP * i, 0)
		b.mouse_default_cursor_shape = Control.CURSOR_POINTING_HAND
		b.pressed.connect(func(): item_pressed.emit(id))
		var icon := TextureRect.new()
		icon.texture = Items.icon(id)
		icon.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
		icon.stretch_mode = TextureRect.STRETCH_KEEP_ASPECT_CENTERED
		icon.position = Vector2(30, 30)
		icon.size = Vector2(90, 90)
		icon.mouse_filter = Control.MOUSE_FILTER_IGNORE
		b.add_child(icon)
		_box.add_child(b)


## Hace volar un objeto desde el mundo hasta su hueco y lo añade al inventario.
func fly_in(id: String, from: Vector2) -> void:
	var s := Sprite2D.new()
	s.texture = Items.icon(id)
	s.position = from
	add_child(s)
	var to := slot_center(GameState.inventory.size())
	var tw := create_tween().set_parallel(true)
	tw.tween_property(s, "position", to, 0.7).set_trans(Tween.TRANS_BACK).set_ease(Tween.EASE_IN_OUT)
	var sz := s.texture.get_size() if s.texture else Vector2(90, 90)
	tw.tween_property(s, "scale", Vector2.ONE * (90.0 / maxf(sz.x, sz.y)), 0.7)
	await tw.finished
	s.queue_free()
	GameState.add_item(id)
	Audio.sfx("sparkle", -8.0)
