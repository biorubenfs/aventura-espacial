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
	# --shot=/ruta.png --shot-delay=s: captura y sale (sirve en cualquier escena, también tras cambiarla)
	var shot := ""
	var delay := 2.0
	for a in OS.get_cmdline_user_args():
		if a.begins_with("--shot="):
			shot = a.trim_prefix("--shot=")
		elif a.begins_with("--shot-delay="):
			delay = float(a.trim_prefix("--shot-delay="))
	if shot != "":
		_take_shot(shot, delay)


func _take_shot(path: String, delay: float) -> void:
	await get_tree().create_timer(delay).timeout
	await RenderingServer.frame_post_draw
	get_viewport().get_texture().get_image().save_png(path)
	get_tree().quit()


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
