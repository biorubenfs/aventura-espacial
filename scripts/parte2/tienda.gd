extends Scenario
## P2E3 — La estación de servicio, por dentro (docs/historia.md).
##
## Puzle 1: coger el cable de cargar del estante → tocar a Gasolin: Duna lo enchufa, se despierta,
##          cuenta lo que pasó y abre la tapa del tablero de tuberías.
## Puzle 2: en el tablero (primer plano), girar las piezas hasta hacer un camino desde el tanque
##          bueno (el amarillo ★, que se encuentra fuera, P2E2) hasta el surtidor (PipeBoard).
##          Después Gasolin sale a esperar junto al surtidor.
##
## Banderas: p2_tienda_vista, p2_cable_cogido, p2_gasolin_despierto, p2_tuberias_conectadas.
##           De P2E2: p2_tanque_encontrado.

signal _board_closed

const ESTACION := "res://scenes/parte2/estacion.tscn"
const TILE := 220.0
const TANK_COLOR := Color("e9c46a")

const RADIO_SONG := "radio"

var _said := {}
var _cuckoo_busy := false
var _gum_busy := false
var _bell_busy := false
var _board := PipeBoard.new()
var _board_layer: CanvasLayer
var _tiles: Array[TextureButton] = []
var _fills: Array[TextureRect] = []
var _entry_fill: ColorRect
var _board_solved := false


## En la Parte 2 Tuerca siempre acompaña a Duna (sin él no se pueden limpiar los paneles).
func _ready() -> void:
	GameState.set_flag(COMPANION_FLAG)
	super._ready()


func _f(flag: String) -> bool:
	return GameState.has_flag(flag)


# ------------------------------------------------------------ estado visual
func update_visuals() -> void:
	var awake := _f("p2_gasolin_despierto")
	var gas: Character = %Gasolin
	gas.visible = not _f("p2_tuberias_conectadas")
	hotspot("Gasolin").enabled = gas.visible
	_set_asleep(not awake)
	%Cable.visible = not _f("p2_cable_cogido")
	hotspot("Cable").enabled = %Cable.visible
	%TapaTablero.visible = not awake
	%CableGasolin.visible = awake and gas.visible
	if %CableGasolin.visible:
		_draw_cable()
	if _f("p2_tuberias_conectadas"):
		%Tablero.modulate = Color(1.1, 1.25, 1.0)


func _set_asleep(asleep: bool) -> void:
	var gas: Character = %Gasolin
	gas.eyes.visible = not asleep
	gas.get_node("%PilaVacia").visible = asleep
	gas.get_node("%PilaLlena").visible = false
	gas.get_node("%Zeta").visible = asleep
	gas.chest.modulate.a = 0.1 if asleep else 0.75
	gas.set_process(not asleep)
	gas.head.rotation = 0.12 if asleep else 0.0


func _draw_cable() -> void:
	var line: Line2D = %CableGasolin
	var from := (%Gasolin as Node2D).global_position + Vector2(60, -150)
	var to: Vector2 = (%Enchufe as Node2D).global_position + Vector2(0, 10)
	line.clear_points()
	for k in 9:
		var t := float(k) / 8.0
		line.add_point(from.lerp(to, t) + Vector2(0, sin(t * PI) * 40.0))


func _process(delta: float) -> void:
	super._process(delta)
	var radio: Node2D = %Radio
	if Audio.is_music_playing(RADIO_SONG):
		radio.scale = Vector2.ONE * (1.0 + 0.04 * absf(sin(Time.get_ticks_msec() / 1000.0 * TAU)))
	else:
		radio.scale = radio.scale.lerp(Vector2.ONE, delta * 8.0)
	var z: Sprite2D = (%Gasolin as Node2D).get_node("%Zeta")
	if z.visible:
		var t := Time.get_ticks_msec() / 1000.0
		z.position = Vector2(110, -190) + Vector2(sin(t * 1.5) * 8.0, -fposmod(t * 20.0, 40.0))
		z.modulate.a = 1.0 - fposmod(t * 20.0, 40.0) / 40.0


func _say_once(key: String, speaker := "DUNA") -> void:
	if _said.has(key):
		return
	_said[key] = true
	await say(key, speaker)


# --------------------------------------------------------------- entrada
func enter() -> void:
	if _f("p2_tienda_vista"):
		return
	await player.walk_to(Vector2(620, 940))
	player.face_towards(%Gasolin.position.x)
	await say("P2_TIENDA_HOLA")
	Audio.sfx("hmm", -8.0)
	await say("P2_TIENDA_PILA")
	GameState.set_flag("p2_tienda_vista")
	progress()


func interact(h: Hotspot) -> void:
	match h.name:
		"Cable":
			await _cable()
		"Gasolin":
			await _gasolin()
		"Tablero":
			await _tablero()
		"Puerta":
			await _salir()
		"Radio":
			await _radio()
		"Campanita":
			_campanita()
		"Reloj":
			_reloj()
		"Maquina":
			await _maquina()


# ---------------------------------------------- puzle 1: despertar a Gasolin
func _cable() -> void:
	await player.reach("medio", 0.1)
	player.lower_arms()
	await pick_up("cable", %Cable)
	GameState.set_flag("p2_cable_cogido")
	await say("P2_TIENDA_CABLE")
	progress()


func _gasolin() -> void:
	var gas: Character = %Gasolin
	if _f("p2_gasolin_despierto"):
		gas.hop(15.0)
		if not _f("p2_tanque_encontrado"):
			await say("P2_GASOLIN_NO_ME_ACUERDO", "GASOLIN")
			await say("P2_TIENDA_AVERIGUAR")
		else:
			await say("P2_GASOLIN_CHARLA", "GASOLIN")
		return
	if not GameState.has_item("cable"):
		Audio.sfx("hmm", -8.0)
		await say("P2_TIENDA_PILA")
		await player.think(Items.icon("cable"))
		return
	await _despertar()


func _despertar() -> void:
	var gas: Character = %Gasolin
	await say("P2_TIENDA_ENCHUFAR")
	player.hold(Items.icon("cable"))
	await player.reach("medio", 0.2)
	player.hold(null)
	GameState.remove_item("cable")
	_draw_cable()
	%CableGasolin.visible = true
	Audio.sfx("tap", -4.0)
	await player.lower_arms()
	# la pila de su pantalla se llena
	Audio.sfx("encendido", -2.0)
	var empty: Sprite2D = gas.get_node("%PilaVacia")
	var full: Sprite2D = gas.get_node("%PilaLlena")
	gas.get_node("%Zeta").visible = false
	for k in 3:
		empty.visible = k % 2 == 0
		full.visible = not empty.visible
		await get_tree().create_timer(0.3, false).timeout
	empty.visible = false
	full.visible = true
	await get_tree().create_timer(0.5, false).timeout
	full.visible = false
	gas.eyes.visible = true
	gas.set_process(true)
	create_tween().tween_property(gas.chest, "modulate:a", 0.75, 0.4)
	create_tween().tween_property(gas.head, "rotation", 0.0, 0.4)
	Audio.sfx("bostezo", -2.0)
	await gas.stretch()
	GameState.set_flag("p2_gasolin_despierto")
	GameState.add_album("p2_gasolin")
	await say("P2_GASOLIN_DESPIERTA", "GASOLIN")
	gas.hop(25.0)
	await say("P2_GASOLIN_PRESENTA", "GASOLIN")
	await say("P2_TIENDA_PRESENTA")
	if companion:
		companion.hop(25.0)
		Audio.sfx("beep2", -6.0)
	await say("P2_GASOLIN_TORMENTA", "GASOLIN")
	await say("P2_GASOLIN_GRACIAS", "GASOLIN")
	await say("P2_TIENDA_PIDE")
	await say("P2_GASOLIN_TUBERIAS", "GASOLIN")
	# Gasolin abre la tapa del tablero
	gas.point(%Tablero.global_position.x)
	Audio.sfx("clank", -4.0)
	var lid: Sprite2D = %TapaTablero
	var tw := create_tween().set_parallel(true)
	tw.tween_property(lid, "position", lid.position + Vector2(40, 380), 0.6).set_trans(Tween.TRANS_QUAD).set_ease(Tween.EASE_IN)
	tw.tween_property(lid, "rotation", 0.6, 0.6)
	tw.tween_property(lid, "modulate:a", 0.0, 0.6)
	await tw.finished
	lid.visible = false
	lid.position -= Vector2(40, 380)
	lid.rotation = 0.0
	lid.modulate.a = 1.0
	if _f("p2_tanque_encontrado"):
		await say("P2_GASOLIN_ESE", "GASOLIN")
		_said["P2_GASOLIN_ESE"] = true
	else:
		await say("P2_GASOLIN_NO_ME_ACUERDO", "GASOLIN")
		await say("P2_TIENDA_AVERIGUAR")
	progress()


# ------------------------------------------------- puzle 2: las tuberías
func _tablero() -> void:
	if _f("p2_tuberias_conectadas"):
		Audio.sfx("sparkle", -8.0)
		return
	if not _f("p2_gasolin_despierto"):
		Audio.sfx("tap", -4.0)
		await say("P2_TIENDA_TABLERO_CERRADO")
		await player.think(load("res://assets/art/personajes/gasolin/pila_vacia.svg"))
		return
	if not _f("p2_tanque_encontrado"):
		await say("P2_GASOLIN_NO_ME_ACUERDO", "GASOLIN")
		await say("P2_TIENDA_AVERIGUAR")
		await player.think(load("res://assets/art/parte2/tanque_amarillo.svg"))
		return
	await _say_once("P2_GASOLIN_ESE", "GASOLIN")
	await _say_once("P2_TIENDA_TUBERIAS")
	await player.reach("medio", 0.0)
	await _open_board()
	player.lower_arms()
	if _board_solved:
		await _conectado()


func _open_board() -> void:
	_board_solved = false
	_tiles.clear()
	_fills.clear()
	_board_layer = CanvasLayer.new()
	_board_layer.layer = 6
	add_child(_board_layer)
	var root := Control.new()
	root.set_anchors_preset(Control.PRESET_FULL_RECT)
	root.mouse_filter = Control.MOUSE_FILTER_STOP
	root.gui_input.connect(func(ev: InputEvent):
		if ev is InputEventMouseButton and ev.pressed and ev.button_index == MOUSE_BUTTON_LEFT:
			_close_board())
	_board_layer.add_child(root)
	var dim := ColorRect.new()
	dim.color = Color(0, 0, 0, 0.55)
	dim.set_anchors_preset(Control.PRESET_FULL_RECT)
	dim.mouse_filter = Control.MOUSE_FILTER_IGNORE
	root.add_child(dim)
	var panel := Panel.new()
	var sb := StyleBoxFlat.new()
	sb.bg_color = Color("2f4c4c")
	sb.border_color = Color("2b1d15")
	sb.set_border_width_all(6)
	sb.set_corner_radius_all(30)
	sb.shadow_color = Color(0, 0, 0, 0.4)
	sb.shadow_size = 14
	panel.add_theme_stylebox_override("panel", sb)
	panel.position = Vector2(460, 170)
	panel.size = Vector2(1000, 700)
	panel.pivot_offset = panel.size / 2.0
	panel.mouse_filter = Control.MOUSE_FILTER_STOP
	root.add_child(panel)
	var grid := Vector2(280, 130)  # esquina de la casilla 0 dentro del panel
	# entrada: el tanque amarillo con su estrella y un tubo hasta la casilla 0
	var tank := TextureRect.new()
	tank.texture = load("res://assets/art/parte2/tanque_amarillo.svg")
	tank.position = Vector2(40, grid.y + TILE / 2.0 - 160)
	tank.mouse_filter = Control.MOUSE_FILTER_IGNORE
	panel.add_child(tank)
	var stub := ColorRect.new()
	stub.color = Color("9aa39c")
	stub.position = Vector2(140, grid.y + TILE / 2.0 - 28)
	stub.size = Vector2(grid.x - 140, 56)
	stub.mouse_filter = Control.MOUSE_FILTER_IGNORE
	panel.add_child(stub)
	_entry_fill = ColorRect.new()
	_entry_fill.color = Color("bfe870")
	_entry_fill.position = stub.position + Vector2(0, 11)
	_entry_fill.size = Vector2(stub.size.x, 34)
	_entry_fill.mouse_filter = Control.MOUSE_FILTER_IGNORE
	panel.add_child(_entry_fill)
	# salida: el surtidor, a la derecha de la casilla 3
	var exit_stub := ColorRect.new()
	exit_stub.color = Color("9aa39c")
	exit_stub.position = Vector2(grid.x + 2 * TILE, grid.y + TILE * 1.5 - 28)
	exit_stub.size = Vector2(60, 56)
	exit_stub.mouse_filter = Control.MOUSE_FILTER_IGNORE
	panel.add_child(exit_stub)
	var pump := TextureRect.new()
	pump.texture = load("res://assets/art/parte2/salida_surtidor.svg")
	pump.position = Vector2(grid.x + 2 * TILE + 20, grid.y + TILE * 1.5 - 160)
	pump.mouse_filter = Control.MOUSE_FILTER_IGNORE
	panel.add_child(pump)
	for i in 4:
		var b := TextureButton.new()
		var straight := PipeBoard.KINDS[i] == PipeBoard.STRAIGHT
		b.texture_normal = load("res://assets/art/parte2/%s.svg" % ("tubo_recto" if straight else "tubo_codo"))
		b.position = grid + Vector2(i % 2, i / 2) * TILE
		b.pivot_offset = Vector2(TILE, TILE) / 2.0
		b.rotation = _board.rot[i] * PI / 2.0
		b.mouse_default_cursor_shape = Control.CURSOR_POINTING_HAND
		var fill := TextureRect.new()
		fill.texture = load("res://assets/art/parte2/%s_lleno.svg" % ("tubo_recto" if straight else "tubo_codo"))
		fill.mouse_filter = Control.MOUSE_FILTER_IGNORE
		b.add_child(fill)
		b.pressed.connect(_turn.bind(i))
		panel.add_child(b)
		_tiles.append(b)
		_fills.append(fill)
	var close := TextureButton.new()
	close.texture_normal = load("res://assets/art/comun/cerrar.svg")
	close.position = Vector2(1400, 150)
	close.mouse_default_cursor_shape = Control.CURSOR_POINTING_HAND
	close.pressed.connect(_close_board)
	root.add_child(close)
	_refresh_fill()
	root.modulate.a = 0.0
	panel.scale = Vector2(0.85, 0.85)
	var tw := create_tween().set_parallel(true)
	tw.tween_property(root, "modulate:a", 1.0, 0.2)
	tw.tween_property(panel, "scale", Vector2.ONE, 0.25).set_trans(Tween.TRANS_BACK).set_ease(Tween.EASE_OUT)
	await _board_closed


func _close_board() -> void:
	if _board_layer == null:
		return
	_board_layer.queue_free()
	_board_layer = null
	_board_closed.emit()


func _turn(i: int) -> void:
	if _board_layer == null or _board_solved:
		return
	_board.turn(i)
	Audio.sfx("clank", -8.0, 0.15)
	var b := _tiles[i]
	var target := b.rotation + PI / 2.0
	var tw := create_tween()
	tw.tween_property(b, "rotation", target, 0.2).set_trans(Tween.TRANS_BACK).set_ease(Tween.EASE_OUT)
	_refresh_fill()
	if _board.solved():
		_board_solved = true
		Audio.sfx("glugluglu", -4.0)
		await get_tree().create_timer(1.2, false).timeout
		_close_board()


## Ilumina las piezas a las que ya llega el combustible.
func _refresh_fill() -> void:
	var filled := _board.filled()
	_entry_fill.visible = _board.openings(PipeBoard.ENTRY_CELL) & PipeBoard.ENTRY_SIDE != 0
	for i in 4:
		var on := filled.has(i)
		if on and not _fills[i].visible:
			Audio.sfx("bubble", -10.0, 0.2)
		_fills[i].visible = on


func _conectado() -> void:
	var gas: Character = %Gasolin
	Audio.sfx("happy", -4.0)
	%Tablero.modulate = Color(1.4, 1.6, 1.2)
	create_tween().tween_property(%Tablero, "modulate", Color(1.1, 1.25, 1.0), 1.0)
	GameState.set_flag("p2_tuberias_conectadas")
	GameState.add_album("p2_tuberias")
	await say("P2_GASOLIN_COMBUSTIBLE", "GASOLIN")
	gas.hop(30.0)
	await player.celebrate()
	await say("P2_GASOLIN_A_REPOSTAR", "GASOLIN")
	# Gasolin sale a esperar junto al surtidor
	%CableGasolin.visible = false
	await gas.walk_to(clamp_to_walk(Vector2(200, 900)))
	var tw := create_tween()
	tw.tween_property(gas, "modulate:a", 0.0, 0.4)
	await tw.finished
	gas.visible = false
	gas.modulate.a = 1.0
	hotspot("Gasolin").enabled = false
	progress()


# --------------------------------------------------------------- salidas
func _salir() -> void:
	Audio.sfx("whoosh", -8.0)
	companion_free = false
	if companion:
		companion.walk_to(clamp_to_walk(Vector2(300, 900)))
	await player.walk_to(Vector2(200, 930))
	Scenes.change_to(ESTACION, "DesdeTienda")


# -------------------------------------------------------------- juguetes
## La radio se enciende y se apaga con cada toque (como la del puente). La canción suena en bucle
## hasta que se apaga o se sale de la tienda.
func _radio() -> void:
	if Audio.is_music_playing(RADIO_SONG):
		Audio.stop_music()
		Audio.sfx("tap", -6.0)
		return
	Audio.music(RADIO_SONG, -8.0)
	if companion and companion_free:
		companion_free = false
		await companion.dance(3.5)
		companion_free = true


func _campanita() -> void:
	if _bell_busy:
		return
	_bell_busy = true
	Audio.sfx("tilin", -4.0)
	var bell: Sprite2D = %Campanita
	var tw := create_tween()
	tw.tween_property(bell, "scale", Vector2(1.15, 0.85), 0.06)
	tw.tween_property(bell, "scale", Vector2.ONE, 0.3).set_trans(Tween.TRANS_ELASTIC).set_ease(Tween.EASE_OUT)
	await tw.finished
	if %Gasolin.visible and _f("p2_gasolin_despierto"):
		(%Gasolin as Character).hop(15.0)
	_bell_busy = false


func _reloj() -> void:
	if _cuckoo_busy:
		return
	_cuckoo_busy = true
	var bird: Sprite2D = %Pajarito
	bird.visible = true
	Audio.sfx("cuco", -4.0)
	var tw := create_tween()
	tw.tween_property(bird, "scale", Vector2.ONE, 0.25).set_trans(Tween.TRANS_BACK).set_ease(Tween.EASE_OUT)
	tw.parallel().tween_property(bird, "position:x", bird.position.x + 30.0, 0.25)
	tw.tween_interval(0.7)
	tw.tween_property(bird, "scale", Vector2(0.1, 0.1), 0.2)
	tw.parallel().tween_property(bird, "position:x", bird.position.x, 0.2)
	await tw.finished
	bird.visible = false
	_cuckoo_busy = false


func _maquina() -> void:
	if _gum_busy:
		return
	_gum_busy = true
	var gum: Sprite2D = %Chicle
	gum.visible = true
	gum.scale = Vector2(0.1, 0.1)
	Audio.sfx("pop", -2.0)
	var tw := create_tween()
	tw.tween_property(gum, "scale", Vector2(1.6, 1.6), 0.42).set_trans(Tween.TRANS_SINE)
	tw.tween_property(gum, "scale", Vector2(2.0, 2.0), 0.06)
	tw.parallel().tween_property(gum, "modulate:a", 0.0, 0.06)
	await tw.finished
	gum.visible = false
	gum.modulate.a = 1.0
	_gum_busy = false
	if not busy and not Dialogue.active and not _said.has("P2_TIENDA_CHICLE"):
		busy = true
		await _say_once("P2_TIENDA_CHICLE")
		busy = false


# ---------------------------------------------------------------- pistas
func _hint_state() -> String:
	if not _f("p2_gasolin_despierto"):
		return "gasolin" if GameState.has_item("cable") else "cable"
	if not _f("p2_tanque_encontrado"):
		return "tanques"
	if not _f("p2_tuberias_conectadas"):
		return "tablero"
	return "salir"


func hint(level: int) -> void:
	if busy or Dialogue.active:
		return
	busy = true
	var state := _hint_state()
	var spot: String = {"cable": "Cable", "gasolin": "Gasolin", "tanques": "Puerta", "tablero": "Tablero",
			"salir": "Puerta"}[state]
	match level:
		1:
			if state in ["tanques", "salir"]:
				await player.point(hotspot(spot).global_position.x)
			else:
				await hotspot(spot).pulse()
		2:
			var icons := {"cable": Items.icon("cable"), "gasolin": Items.icon("cable"),
					"tanques": load("res://assets/art/parte2/tanque_amarillo.svg"),
					"tablero": load("res://assets/art/parte2/tubo_codo.svg"),
					"salir": load("res://assets/art/parte2/manguera.svg")}
			var keys := {"cable": "P2_TIENDA_PISTA_CABLE", "gasolin": "P2_TIENDA_PILA",
					"tanques": "P2_TIENDA_AVERIGUAR", "tablero": "P2_TIENDA_PISTA_TABLERO",
					"salir": "P2_TIENDA_PISTA_SALIR"}
			player.think(icons[state], 4.0)
			await say(keys[state])
		3:
			hotspot(spot).pulse()
			var x := hotspot(spot).global_position.x
			if state == "tablero" and %Gasolin.visible:
				await say("P2_GASOLIN_PISTA_GIRAR", "GASOLIN")
				await (%Gasolin as Character).point(x)
			elif companion:
				companion_free = false
				if state in ["cable", "gasolin"]:
					await say("P2_TIENDA_PISTA_TUERCA_CABLE", "TUERCA")
				await companion.point(x)
				companion_free = true
			else:
				await get_tree().create_timer(0.5, false).timeout
	busy = false


# ------------------------------------------------------------------ demo
## Paso propio: "tuberias" abre el tablero y gira las piezas hasta hacer el camino.
func demo_step(step: String) -> bool:
	if step != "tuberias":
		return false
	activate(hotspot("Tablero"))
	while _board_layer == null:
		await get_tree().process_frame
	await get_tree().create_timer(0.8, false).timeout
	while _board_layer != null and not _board.solved():
		var i := _board.wrong_piece()
		_tiles[i].pressed.emit()
		await get_tree().create_timer(0.45, false).timeout
	while busy:
		await get_tree().process_frame
	return true


func _exit_tree() -> void:
	super._exit_tree()
	if Audio.is_music_playing(RADIO_SONG):
		Audio.stop_music(0.3)
