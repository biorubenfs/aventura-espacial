extends Node2D
## Menú principal: un botón grande para jugar (o continuar la partida guardada) y, debajo,
## nueva partida, opciones y salir. Todos con dibujo y palabra. Hay una sola partida
## guardada; empezar una nueva o salir piden confirmación con ✔ / ✖.

const FIRST_SCENARIO := "res://scenes/parte1/puente.tscn"

@onready var ui: CanvasLayer = $UI
@onready var main_button: BigButton = $UI/Principal
@onready var new_button: BigButton = $UI/Secundarios/Nueva
@onready var options_button: BigButton = $UI/Secundarios/Opciones
@onready var quit_button: BigButton = $UI/Secundarios/Salir

var _options: OptionsPanel
var _confirm: ConfirmDialog
## Escenario donde se quedó la partida guardada ("" si no hay ninguna que continuar).
var _saved_scenario := ""


func _ready() -> void:
	get_tree().paused = false
	Input.set_custom_mouse_cursor(load("res://assets/art/comun/cursor.svg"), Input.CURSOR_ARROW, Vector2(6, 4))
	Input.set_custom_mouse_cursor(load("res://assets/art/comun/cursor_activo.svg"),
			Input.CURSOR_POINTING_HAND, Vector2(6, 4))
	Audio.ambient("hum", -18.0)
	if GameState.load_game() and ResourceLoader.exists(GameState.scenario):
		_saved_scenario = GameState.scenario
	main_button.key = "COMUN_CONTINUAR" if _saved_scenario != "" else "COMUN_JUGAR"
	new_button.visible = _saved_scenario != ""
	quit_button.visible = PauseMenu.can_quit()
	main_button.pressed.connect(_on_main)
	new_button.pressed.connect(_on_new_game)
	options_button.pressed.connect(func(): _options.open())
	quit_button.pressed.connect(_on_quit)
	_options = OptionsPanel.new()
	ui.add_child(_options)
	_confirm = ConfirmDialog.new()
	ui.add_child(_confirm)
	# pruebas y capturas: --abrir=opciones|nueva|salir
	for a in OS.get_cmdline_user_args():
		match a:
			"--abrir=opciones":
				_options.open()
			"--abrir=nueva":
				_on_new_game()
			"--abrir=salir":
				_on_quit()


func _on_main() -> void:
	if _saved_scenario != "":
		_start(_saved_scenario)
	else:
		GameState.new_game()
		_start(FIRST_SCENARIO)


func _on_new_game() -> void:
	if not await _confirm.ask(new_button.picture, "COMUN_PREGUNTA_NUEVA"):
		return
	GameState.delete_save()
	GameState.new_game()
	_start(FIRST_SCENARIO)


func _on_quit() -> void:
	if await _confirm.ask(quit_button.picture, "COMUN_PREGUNTA_SALIR"):
		get_tree().quit()


func _start(path: String) -> void:
	Audio.sfx("happy", -6.0)
	Scenes.change_to(path)
