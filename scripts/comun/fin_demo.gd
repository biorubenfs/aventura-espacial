extends Node2D
## Pantalla de fin de la demo (rebanada vertical de P1E1).


func _ready() -> void:
	Input.set_custom_mouse_cursor(load("res://assets/art/comun/cursor.svg"), Input.CURSOR_ARROW, Vector2(6, 4))
	Audio.sfx("happy", -4.0)
	$UI/Volver.pressed.connect(func(): Scenes.change_to("res://scenes/menu/menu.tscn"))
	var duna := $Duna as Character
	await get_tree().create_timer(0.6).timeout
	duna.celebrate()
	for a in OS.get_cmdline_user_args():
		if a.begins_with("--shot="):
			await get_tree().create_timer(1.5).timeout
			await RenderingServer.frame_post_draw
			get_viewport().get_texture().get_image().save_png(a.trim_prefix("--shot="))
			get_tree().quit()
