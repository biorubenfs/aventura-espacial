extends CanvasLayer
## Menú de pausa, disponible en todo momento durante el juego (no en el menú principal).
## Un botón de pausa arriba a la derecha (o Esc) para el juego y abre: seguir jugando,
## opciones, menú principal y salir. La partida ya se guarda sola (GameState), así que
## volver al menú o salir no pierde nada importante.

const MAIN_MENU := "res://scenes/menu/menu.tscn"
const BUTTON_SIZE := 110.0
const MARGIN := 30.0

var _button: TextureButton
var _menu: MenuOverlay
var _options: OptionsPanel
var _confirm: ConfirmDialog


func _ready() -> void:
	layer = 30  # por encima de diálogos (20) e inventario (10), por debajo del fundido (50)
	process_mode = PROCESS_MODE_ALWAYS
	_button = TextureButton.new()
	_button.texture_normal = load("res://assets/art/comun/boton_pausa.svg")
	_button.position = Vector2(1920.0 - BUTTON_SIZE - MARGIN, MARGIN)
	_button.mouse_default_cursor_shape = Control.CURSOR_POINTING_HAND
	_button.focus_mode = Control.FOCUS_NONE
	_button.visible = false
	_button.pressed.connect(open)
	add_child(_button)

	_menu = MenuOverlay.new()
	_menu.content.add_child(MenuOverlay.label(tr("COMUN_PAUSA"), 56))
	var r := MenuOverlay.row(50)
	r.add_child(_menu_button("menu_continuar", "COMUN_SEGUIR", close))
	r.add_child(_menu_button("menu_opciones", "COMUN_OPCIONES", _on_options))
	r.add_child(_menu_button("menu_inicio", "COMUN_MENU_PRINCIPAL", _on_main_menu))
	if can_quit():
		r.add_child(_menu_button("menu_salir", "COMUN_SALIR", _on_quit))
	_menu.content.add_child(r)
	add_child(_menu)

	_options = OptionsPanel.new()
	_options.closed.connect(_menu.open)
	add_child(_options)
	_confirm = ConfirmDialog.new()
	add_child(_confirm)
	_open_from_cmdline()


## Pruebas y capturas: --abrir=pausa|opciones|salir abre ese menú al entrar en el juego;
## --abrir=inicio vuelve al menú principal. --abrir-tras=<s> fija cuándo (1 s por defecto).
func _open_from_cmdline() -> void:
	var what := ""
	var delay := 1.0
	for a in OS.get_cmdline_user_args():
		if a.begins_with("--abrir="):
			what = a.trim_prefix("--abrir=")
		elif a.begins_with("--abrir-tras="):
			delay = float(a.trim_prefix("--abrir-tras="))
	if not what in ["pausa", "opciones", "salir", "inicio"]:
		return
	while not in_game() or Scenes.changing:
		await get_tree().create_timer(0.2).timeout
	await get_tree().create_timer(delay).timeout
	open()
	match what:
		"opciones":
			_on_options()
		"salir":
			_on_quit()
		"inicio":
			print("PAUSA: al menú principal (frase activa: %s)" % Dialogue.active)
			_on_main_menu()


func _menu_button(picture: String, key: String, action: Callable) -> BigButton:
	var b := BigButton.make(load("res://assets/art/comun/%s.svg" % picture), key, 160, 38, true)
	b.custom_minimum_size.x = 230
	b.pressed.connect(action)
	return b


func _process(_delta: float) -> void:
	_button.visible = in_game() and not is_open()


func _unhandled_key_input(event: InputEvent) -> void:
	if event.pressed and not event.echo and event.keycode == KEY_ESCAPE:
		if is_open():
			if not _confirm.visible and not _options.visible:
				close()
		else:
			open()
		get_viewport().set_input_as_handled()


## Si hay una partida en marcha (cualquier escena que no sea el menú principal).
func in_game() -> bool:
	var s := get_tree().current_scene
	return s != null and s.scene_file_path != MAIN_MENU


func is_open() -> bool:
	return _menu.visible or _options.visible or _confirm.visible


## En la web no se puede cerrar la pestaña desde el juego: allí no hay botón de salir.
static func can_quit() -> bool:
	return not OS.has_feature("web")


func open() -> void:
	if is_open() or not in_game() or Scenes.changing:
		return
	get_tree().paused = true
	_menu.open()


func close() -> void:
	_menu.close()
	_options.close()
	get_tree().paused = false


func _on_options() -> void:
	_menu.close()
	_options.open()


func _on_main_menu() -> void:
	close()
	Dialogue.stop()
	Scenes.change_to(MAIN_MENU)


func _on_quit() -> void:
	_menu.close()
	if await _confirm.ask(load("res://assets/art/comun/menu_salir.svg"), "COMUN_PREGUNTA_SALIR"):
		get_tree().quit()
	else:
		_menu.open()
