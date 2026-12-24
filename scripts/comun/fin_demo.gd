extends Node2D
## Pantalla de fin de la demo (rebanada vertical de P1E1).


func _ready() -> void:
	Input.set_custom_mouse_cursor(load("res://assets/art/comun/cursor.svg"), Input.CURSOR_ARROW, Vector2(6, 4))
	Audio.sfx("happy", -4.0)
	$UI/Volver.pressed.connect(func(): Scenes.change_to("res://scenes/menu/menu.tscn"))
	var duna := $Duna as Character
	await get_tree().create_timer(0.6, false).timeout
	duna.celebrate()
