extends CanvasLayer
## Cambio de escenario con fundido. `entry` es el punto de entrada que el escenario
## nuevo usa para colocar a la protagonista (un Marker2D dentro de su nodo Entradas).

var entry := ""
var changing := false
var _fade: ColorRect


func _ready() -> void:
	layer = 50
	_fade = ColorRect.new()
	_fade.color = Color(0.03, 0.02, 0.02, 0.0)
	_fade.set_anchors_preset(Control.PRESET_FULL_RECT)
	_fade.mouse_filter = Control.MOUSE_FILTER_IGNORE
	add_child(_fade)


func change_to(path: String, entry_point := "") -> void:
	if changing:
		return
	changing = true
	_fade.mouse_filter = Control.MOUSE_FILTER_STOP
	await fade(1.0, 0.4)
	Audio.stop_all_ambient(0.3)
	entry = entry_point
	get_tree().change_scene_to_file(path)
	await get_tree().process_frame
	await get_tree().process_frame
	await fade(0.0, 0.5)
	_fade.mouse_filter = Control.MOUSE_FILTER_IGNORE
	changing = false


func fade(alpha: float, time: float) -> void:
	var tw := create_tween()
	tw.tween_property(_fade, "color:a", alpha, time)
	await tw.finished
