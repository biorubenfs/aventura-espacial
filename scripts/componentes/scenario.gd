class_name Scenario
extends Node2D
## Base de todos los escenarios jugables.
##
## Se encarga de: colocar a la protagonista en su entrada, caminar por el suelo,
## detectar y activar puntos calientes (Hotspot), cursor, inventario, pistas,
## guardado automático y modo demo para pruebas.
##
## La escena de cada escenario necesita (con nombre único, %): Duna (Character),
## WalkArea (Polygon2D con el suelo) y Entradas (Marker2D hijos; "Inicio" por defecto).
## Cada escenario sobrescribe: update_visuals(), enter(), interact(), hint() y,
## si lo necesita, use_inventory_item() y demo_step().

## Bucles ambientales del escenario.
@export var ambient: Array[String] = ["hum"]

const CURSOR := preload("res://assets/art/comun/cursor.svg")
const COMPANION_SCENE := "res://scenes/comun/tuerca.tscn"
## Bandera que indica que Tuerca acompaña a Duna (desde P1E2).
const COMPANION_FLAG := "tuerca_acompana"
const CURSOR_ACTIVE := preload("res://assets/art/comun/cursor_activo.svg")

var player: Character
## Tuerca, si está en la escena o acompaña a Duna. null si no.
var companion: Character
## Si es false, el escenario está dirigiendo a Tuerca (y no se gira solo a mirar a Duna).
var companion_free := true
var inventory: InventoryBar
var busy := false
var demo := false

var _walk: PackedVector2Array
var _hovered: Hotspot


func _ready() -> void:
	_parse_cmdline()
	player = %Duna
	var area := %WalkArea as Polygon2D
	_walk = area.global_transform * area.polygon
	area.visible = false
	GameState.scenario = scene_file_path
	_place_player(Scenes.entry)
	_setup_companion()
	inventory = InventoryBar.new()
	inventory.item_pressed.connect(_on_item_pressed)
	add_child(inventory)
	_set_cursor(false)
	for a in ambient:
		Audio.ambient(a, -16.0)
	Hints.provider = hint
	Hints.reset()
	update_visuals()
	GameState.save_game()
	await get_tree().process_frame
	busy = true
	await enter()
	busy = false
	if demo:
		_run_demo()


func _exit_tree() -> void:
	Hints.clear()


func _place_player(entry_name: String) -> void:
	var entries := get_node_or_null("%Entradas")
	if entries == null:
		return
	var m := entries.get_node_or_null(entry_name if entry_name != "" else "Inicio") as Node2D
	if m == null:
		m = entries.get_node_or_null("Inicio")
	if m:
		player.position = m.position
		player.set_facing(1 if m.scale.x >= 0.0 else -1)


func _setup_companion() -> void:
	companion = get_node_or_null("%Tuerca") as Character
	if companion == null and GameState.has_flag(COMPANION_FLAG):
		companion = (load(COMPANION_SCENE) as PackedScene).instantiate() as Character
		companion.name = "Tuerca"
		player.add_sibling(companion)
		companion.position = companion_spot()
		companion.set_facing(player.facing)
	if companion and companion.get_node_or_null("Toque") == null:
		var h := Hotspot.new()
		h.name = "Toque"
		h.highlight = NodePath("../Rig")
		h.pick_priority = 3
		h.instant = true
		var cs := CollisionShape2D.new()
		var rect := RectangleShape2D.new()
		rect.size = Vector2(230, 520)
		cs.shape = rect
		cs.position = Vector2(0, -260)
		h.add_child(cs)
		companion.add_child(h)


## Punto junto a Duna donde se coloca Tuerca al entrar. Como luego no se mueve, se busca el sitio
## cercano donde su cuerpo tape menos puntos calientes (lo ideal, ninguno): así lo que quede detrás
## de él se sigue pudiendo tocar por la parte que se ve.
func companion_spot() -> Vector2:
	var best := player.position
	var best_cover := INF
	for i in range(16):  # detrás de Duna, delante, un poco más lejos... (pasos de 60 px)
		var dx := (170.0 + 60.0 * float(i / 2)) * (-1.0 if i % 2 == 0 else 1.0)
		for dy in [-12.0, 60.0]:
			var p := clamp_to_walk(player.position + Vector2(dx * player.facing, dy))
			if p.distance_to(player.position) < 120.0:
				continue  # el suelo se acaba: quedaría encima de Duna
			var cover := _hotspot_cover(p)
			if cover < best_cover:
				best = p
				best_cover = cover
				if cover == 0:
					return best
	return best


## Cuántos puntos de la silueta de Tuerca (de pie en p) caen sobre puntos calientes ajenos.
func _hotspot_cover(p: Vector2) -> int:
	var n := 0
	for y in [-40.0, -140.0, -240.0, -340.0, -440.0]:
		for x in [-80.0, 0.0, 80.0]:
			var h := hotspot_at(p + Vector2(x, y))
			if h and not (companion and companion.is_ancestor_of(h)):
				n += 1
	return n


## Tuerca no sigue a Duna por la sala (distrae): se queda quieto donde entró y solo se gira
## para mirarla cuando ella se para. Los escenarios lo mueven solo cuando hace falta.
func _update_companion() -> void:
	if companion == null or not companion_free or companion.walking or player.walking:
		return
	if not GameState.has_flag(COMPANION_FLAG):
		return
	var dx := player.position.x - companion.position.x
	if absf(dx) > 40.0 and signf(dx) != float(companion.facing):
		companion.face_towards(player.position.x)


## Tuerca reacciona cuando lo tocan (cada escenario puede cambiarlo).
func touch_companion() -> void:
	Audio.sfx("beep%d" % (randi() % 5 + 1), -6.0)
	companion.hop(30.0)


# --------------------------------------------------- para cada escenario
## Ajusta el aspecto del escenario según GameState (al entrar y al cargar partida).
func update_visuals() -> void:
	pass


## Escena de entrada (corrutina). Se ejecuta con el escenario bloqueado.
func enter() -> void:
	pass


## Qué pasa al tocar un punto caliente (corrutina). Se llama con la protagonista ya allí.
func interact(_h: Hotspot) -> void:
	pass


## Pista de nivel 1, 2 o 3 según el estado actual (corrutina).
func hint(_level: int) -> void:
	pass


## Paso de demo propio (por ejemplo, pulsar un botón). Devuelve true si lo ha tratado.
func demo_step(_step: String) -> bool:
	return false


# ---------------------------------------------------------------- ayudas
func say(key: String, speaker := "DUNA") -> void:
	await Dialogue.say(speaker, key)


## El jugador ha avanzado en un puzle: reinicia las pistas y guarda.
func progress() -> void:
	Hints.reset()
	GameState.save_game()


## Coge un objeto del escenario: lo esconde, desactiva los puntos calientes que lo iluminan (para
## que no se pueda coger otra vez) y lo hace volar al inventario.
func pick_up(id: String, from: Node2D) -> void:
	from.visible = false
	for n in get_tree().get_nodes_in_group(&"hotspots"):
		var h := n as Hotspot
		if is_ancestor_of(h) and h.target() == from:
			h.enabled = false
	Audio.sfx("pickup", -4.0)
	await inventory.fly_in(id, from.global_position)


func hotspot(hname: String) -> Hotspot:
	for n in get_tree().get_nodes_in_group(&"hotspots"):
		if n.name == hname and is_ancestor_of(n):
			return n as Hotspot
	return null


func hotspot_at(pos: Vector2) -> Hotspot:
	var best: Hotspot = null
	for n in get_tree().get_nodes_in_group(&"hotspots"):
		var h := n as Hotspot
		if is_ancestor_of(h) and h.contains(pos) and (best == null or h.pick_priority > best.pick_priority):
			best = h
	return best


func clamp_to_walk(p: Vector2) -> Vector2:
	if _walk.is_empty() or Geometry2D.is_point_in_polygon(p, _walk):
		return p
	var best := p
	var best_d := INF
	for i in _walk.size():
		var c := Geometry2D.get_closest_point_to_segment(p, _walk[i], _walk[(i + 1) % _walk.size()])
		var d := c.distance_squared_to(p)
		if d < best_d:
			best_d = d
			best = c
	return best + (_walk_center() - best).normalized() * 2.0


func _walk_center() -> Vector2:
	var c := Vector2.ZERO
	for v in _walk:
		c += v
	return c / maxf(_walk.size(), 1)


# -------------------------------------------------------------- entrada
func _process(_delta: float) -> void:
	Hints.paused = busy or Dialogue.active or Scenes.changing or demo
	_update_companion()
	var h: Hotspot = null if (busy or Dialogue.active) else hotspot_at(get_global_mouse_position())
	if h != _hovered:
		if _hovered:
			_hovered.set_hovered(false)
		if h:
			h.set_hovered(true)
		_hovered = h
		_set_cursor(h != null)


func _set_cursor(active: bool) -> void:
	Input.set_custom_mouse_cursor(CURSOR_ACTIVE if active else CURSOR, Input.CURSOR_ARROW, Vector2(6, 4))
	Input.set_custom_mouse_cursor(CURSOR_ACTIVE, Input.CURSOR_POINTING_HAND, Vector2(6, 4))


func _unhandled_input(event: InputEvent) -> void:
	if event is InputEventMouseButton and event.pressed and event.button_index == MOUSE_BUTTON_LEFT:
		_on_click(get_global_mouse_position())


func _on_click(pos: Vector2) -> void:
	if Dialogue.active or Scenes.changing:
		return
	var h := hotspot_at(pos)
	if h and h.name == "Toque" and companion and h.get_parent() == companion:
		if not busy:
			touch_companion()
		return
	if h and h.instant:
		interact(h)
		return
	if busy:
		return
	if h == null:
		_ripple(pos)
		player.walk_to(clamp_to_walk(pos))
		return
	await activate(h)


func activate(h: Hotspot) -> void:
	if h.instant:
		await interact(h)
		return
	busy = true
	var sp: Variant = h.stand_point()
	if sp != null:
		await player.walk_to(clamp_to_walk(sp))
		player.set_facing(h.facing)
	await interact(h)
	busy = false


func _on_item_pressed(id: String) -> void:
	if busy or Dialogue.active:
		return
	busy = true
	await say(Items.desc(id))
	busy = false


func _ripple(pos: Vector2) -> void:
	Audio.sfx("tap", -12.0, 0.1)
	var r := Sprite2D.new()
	r.texture = load("res://assets/art/comun/anillo.svg")
	r.position = pos
	r.scale = Vector2(0.2, 0.08)
	add_child(r)
	var tw := create_tween().set_parallel(true)
	tw.tween_property(r, "scale", Vector2(0.8, 0.3), 0.45).set_trans(Tween.TRANS_QUAD).set_ease(Tween.EASE_OUT)
	tw.tween_property(r, "modulate:a", 0.0, 0.45)
	tw.chain().tween_callback(r.queue_free)


# ------------------------------------------------------- demo y capturas
## Argumentos tras `--` (ver docs/flujo-de-trabajo.md):
##   --demo=paso1,paso2   pasos = nombres de Hotspot o pasos propios (demo_step)
##   --shot=/ruta.png --shot-delay=3    captura y sale (lo hace el autoload Scenes)
##   --hints-fast         pistas 10 veces más rápidas (para probarlas)
##   --flags=a,b          activa banderas antes de empezar (probar un escenario a mitad)
##   --items=a,b          mete objetos en el inventario
var _demo_steps := PackedStringArray()


func _parse_cmdline() -> void:
	if Engine.has_meta(&"args_usados"):
		return  # solo se aplican en el primer escenario que se carga
	Engine.set_meta(&"args_usados", true)
	var args := {}
	for a in OS.get_cmdline_user_args():
		var kv := a.trim_prefix("--").split("=", true, 1)
		args[kv[0]] = kv[1] if kv.size() > 1 else ""
	if args.has("demo"):
		demo = true
		_demo_steps = args["demo"].split(",", false)
		GameState.save_enabled = false
		Dialogue.speed = 8.0
		Dialogue.auto_advance = true
	if args.has("flags") or args.has("items") or args.has("shot"):
		GameState.save_enabled = false  # las pruebas no pisan la partida guardada
	for f in String(args.get("flags", "")).split(",", false):
		GameState.set_flag(f)
	for it in String(args.get("items", "")).split(",", false):
		GameState.add_item(it)
	if args.has("hints-fast"):
		Hints.time_scale = 10.0


func _run_demo() -> void:
	for step in _demo_steps:
		print("DEMO paso: ", step)
		if await demo_step(step):
			continue
		var h := hotspot(step)
		if h == null:
			push_warning("Paso de demo desconocido: " + step)
			continue
		await activate(h)
		await get_tree().create_timer(0.15, false).timeout
	print("DEMO_OK flags=%s inventario=%s" % [GameState.flags, GameState.inventory])
	demo = false

