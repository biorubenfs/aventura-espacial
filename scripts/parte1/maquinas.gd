extends Scenario
## P1E2 — La sala de máquinas (docs/historia.md).
##
## Puzle 1: coger la aceitera de la estantería → aceitar a Tuerca: se une a Duna.
## Puzle 2: Tuerca abre la caja atascada → coger la llave inglesa → apretar la tubería.
## Puzle 3: colocar las pilas en el motor, de la pequeña a la grande: vuelve la luz.
##
## Banderas: p1_maquinas_vista, p1_tuerca_libre (+ tuerca_acompana), p1_caja_abierta,
##           p1_llave_cogida, p1_tuberia_arreglada, p1_pila_<tamaño>, p1_motor_en_marcha.

const PUENTE := "res://scenes/parte1/puente.tscn"
const INVERNADERO := "res://scenes/parte1/invernadero.tscn"
const SIZES: Array[String] = ["pequena", "mediana", "grande"]
const DARK := Color(0.6, 0.58, 0.64)
const LIT := Color(1, 0.97, 0.93)
## Aguja del manómetro: zona roja y zona verde (radianes).
const NEEDLE_RED := 0.7
const NEEDLE_GREEN := -0.7

var _steam: CPUParticles2D
var _said := {}
var _cat_busy := false
var _burp_busy := false
var _whistle_busy := false
var _buttons_n := 0


func _ready() -> void:
	ambient = []
	_build_fx()
	super._ready()


func _f(flag: String) -> bool:
	return GameState.has_flag(flag)


# ------------------------------------------------------------ estado visual
func update_visuals() -> void:
	var freed := _f("p1_tuerca_libre")
	%Aceitera.visible = not GameState.has_item("aceitera") and not freed
	hotspot("Aceitera").enabled = %Aceitera.visible
	hotspot("TuercaSentado").enabled = not freed
	companion.get_node("Toque").enabled = freed
	companion_free = freed
	if freed:
		companion.sit(false, false)
		companion.position = companion_spot()
		companion.set_facing(player.facing)
	else:
		companion.sit(true, false)
		companion.set_facing(-1)
		(companion.eyes as CanvasItem).modulate = Color(0.75, 0.75, 0.75)
	%Tapa.rotation = -1.9 if _f("p1_caja_abierta") else 0.0
	%Llave.visible = _f("p1_caja_abierta") and not _f("p1_llave_cogida")
	var fixed := _f("p1_tuberia_arreglada")
	_steam.emitting = not fixed
	%Parche.visible = fixed
	%Aguja.rotation = NEEDLE_GREEN if fixed else NEEDLE_RED
	for s in SIZES:
		var placed := _f("p1_pila_" + s)
		get_node("%Pila_" + s).visible = not placed
		get_node("%Hueco_" + s).visible = placed
		hotspot("Pila_" + s).enabled = not placed
	var running := _f("p1_motor_en_marcha")
	%Luz.color = LIT if running else DARK
	for i in 3:
		get_node("%%Luz%d" % i).visible = running
	if running:
		Audio.ambient("motor", -14.0)
	elif not fixed:
		Audio.ambient("hiss", -12.0)


func _build_fx() -> void:
	_steam = CPUParticles2D.new()
	_steam.texture = load("res://assets/art/parte1/vapor.svg")
	_steam.amount = 40
	_steam.lifetime = 1.6
	_steam.preprocess = 1.6
	_steam.direction = Vector2(1, -0.15)
	_steam.spread = 14.0
	_steam.gravity = Vector2(0, -60)
	_steam.initial_velocity_min = 260.0
	_steam.initial_velocity_max = 380.0
	_steam.damping_min = 80.0
	_steam.damping_max = 120.0
	_steam.scale_amount_min = 0.8
	_steam.scale_amount_max = 1.6
	var curve := Curve.new()
	curve.add_point(Vector2(0, 0.4))
	curve.add_point(Vector2(1, 2.6))
	_steam.scale_amount_curve = curve
	var g := Gradient.new()
	g.set_color(0, Color(1, 1, 1, 0.8))
	g.set_color(1, Color(1, 1, 1, 0))
	_steam.color_ramp = g
	%Vapor.add_child(_steam)


func _process(delta: float) -> void:
	super._process(delta)
	var t := Time.get_ticks_msec() / 1000.0
	%Fuego.modulate.a = 0.55 + 0.2 * sin(t * 7.0) + 0.1 * sin(t * 13.0)
	if not _cat_busy:
		%Cola.rotation = sin(t * 1.3) * 0.15
	if _f("p1_motor_en_marcha"):
		%Volante.rotation += delta * 4.0
		%Motor.position.y = 872.0 + sin(t * 40.0) * 0.8
	elif not _f("p1_tuberia_arreglada"):
		%Aguja.rotation = NEEDLE_RED + sin(t * 23.0) * 0.06


func _say_once(key: String, speaker := "DUNA") -> void:
	if _said.has(key):
		return
	_said[key] = true
	await say(key, speaker)


# --------------------------------------------------------------- entrada
func enter() -> void:
	if _f("p1_maquinas_vista"):
		return
	companion_free = false
	await player.walk_to(Vector2(560, 940))
	player.face_towards(companion.position.x)
	await say("P1_MAQUINAS_OSCURO")
	await say("P1_MAQUINAS_HOLA_TUERCA")
	await _tuerca_creak()
	await say("P1_MAQUINAS_TUERCA_OXIDADO", "TUERCA")
	GameState.set_flag("p1_maquinas_vista")
	progress()


func interact(h: Hotspot) -> void:
	match h.name:
		"Aceitera":
			await _aceitera()
		"TuercaSentado":
			await _tuerca()
		"Caja":
			await _caja()
		"Tuberia":
			await _tuberia()
		"Motor":
			await _motor()
		"Puerta":
			await _salir(PUENTE, "DesdeMaquinas", Vector2(160, 905))
		"Pasillo":
			await _salir(INVERNADERO, "DesdeMaquinas", Vector2(1880, 920))
		"Caldera":
			await _caldera()
		"Gato":
			await _gato()
		"PanelBotones":
			await _botones()
		"Volante":
			await _silbato()
		_:
			if h.name.begins_with("Pila_"):
				await _pila(h.name.trim_prefix("Pila_"))


func touch_companion() -> void:
	super.touch_companion()
	if _f("p1_motor_en_marcha"):
		companion.dance(2.0)


# ------------------------------------------------------------- puzle 1
func _aceitera() -> void:
	await player.reach("alto", 0.1)
	player.lower_arms()
	await pick_up("aceitera", %Aceitera)
	await say("P1_MAQUINAS_ACEITERA")
	progress()


func _tuerca() -> void:
	if not GameState.has_item("aceitera"):
		await _tuerca_creak()
		await say("P1_MAQUINAS_TUERCA_NO_PUEDE", "TUERCA")
		await player.think(Items.icon("aceitera"))
		return
	await say("P1_MAQUINAS_ACEITE")
	player.hold(Items.icon("aceitera"))
	await player.reach("bajo", 0.0)
	Audio.sfx("chorro", -4.0)
	await player.rub(2)
	player.hold(null)
	GameState.remove_item("aceitera")
	await player.lower_arms()
	# Tuerca vuelve a la vida
	var eyes := companion.eyes as CanvasItem
	create_tween().tween_property(eyes, "modulate", Color.WHITE, 0.4)
	Audio.sfx("beep3", -4.0)
	await get_tree().create_timer(0.4, false).timeout
	companion.sit(false)
	Audio.sfx("clank", -6.0)
	await get_tree().create_timer(0.5, false).timeout
	companion.set_facing(-1)
	await companion.stretch()
	await say("P1_MAQUINAS_TUERCA_GRACIAS", "TUERCA")
	await say("P1_MAQUINAS_PLAN")
	await say("P1_MAQUINAS_TUERCA_SI", "TUERCA")
	companion.hop(40.0)
	await player.celebrate()
	GameState.set_flag("p1_tuerca_libre")
	GameState.set_flag(COMPANION_FLAG)
	hotspot("TuercaSentado").enabled = false
	companion.get_node("Toque").enabled = true
	companion_free = true
	progress()


func _tuerca_creak() -> void:
	Audio.sfx("creak", -2.0)
	var tw := create_tween()
	tw.tween_property(companion.arm_front, "rotation", -0.5, 0.35).set_trans(Tween.TRANS_SINE)
	tw.tween_property(companion.arm_front, "rotation", -0.3, 0.15)
	tw.tween_property(companion.arm_front, "rotation", 0.0, 0.3)
	await tw.finished


# ------------------------------------------------------------- puzle 2
func _caja() -> void:
	if _f("p1_caja_abierta"):
		if _f("p1_llave_cogida"):
			Audio.sfx("tap", -6.0)
			return
		await player.reach("bajo", 0.1)
		player.lower_arms()
		await pick_up("llave", %Llave)
		GameState.set_flag("p1_llave_cogida")
		await say("P1_MAQUINAS_LLAVE")
		progress()
		return
	await player.reach("bajo", 0.1)
	Audio.sfx("clank", -8.0)
	await _shake(%Caja)
	await player.lower_arms()
	if not _f("p1_tuerca_libre"):
		await say("P1_MAQUINAS_CAJA_ATASCADA")
		return
	# Tuerca la abre con su fuerza
	companion_free = false
	await say("P1_MAQUINAS_CAJA_TUERCA")
	await companion.walk_to(Vector2(1110, 935))
	companion.set_facing(-1)
	await say("P1_MAQUINAS_TUERCA_FUERZA", "TUERCA")
	await companion.reach("bajo", 0.1)
	Audio.sfx("creak", -8.0)
	await _shake(%Caja)
	Audio.sfx("clank", -2.0)
	var tw := create_tween()
	tw.tween_property(%Tapa, "rotation", -1.9, 0.35).set_trans(Tween.TRANS_BACK).set_ease(Tween.EASE_OUT)
	await tw.finished
	%Llave.visible = true
	Audio.sfx("sparkle", -6.0)
	companion.lower_arms()
	await companion.hop(30.0)
	GameState.set_flag("p1_caja_abierta")
	companion_free = true
	progress()


func _shake(n: Node2D) -> void:
	var x := n.position.x
	var tw := create_tween()
	for d in [6.0, -6.0, 4.0, -3.0, 0.0]:
		tw.tween_property(n, "position:x", x + d, 0.05)
	await tw.finished


func _tuberia() -> void:
	if _f("p1_tuberia_arreglada"):
		Audio.sfx("tap", -6.0)
		return
	if not GameState.has_item("llave"):
		await _say_once("P1_MAQUINAS_VAPOR")
		await player.think(Items.icon("llave"))
		return
	player.hold(Items.icon("llave"))
	await player.reach("medio", 0.0)
	for i in 3:
		Audio.sfx("clank", -4.0, 0.1)
		await player.rub(1)
	player.hold(null)
	GameState.remove_item("llave")
	_steam.emitting = false
	Audio.stop_ambient("hiss", 0.8)
	%Parche.visible = true
	%Parche.scale = Vector2.ZERO
	create_tween().tween_property(%Parche, "scale", Vector2(0.8, 0.8), 0.3).set_trans(Tween.TRANS_BACK)
	var tw := create_tween()
	tw.tween_property(%Aguja, "rotation", NEEDLE_GREEN, 1.0).set_trans(Tween.TRANS_ELASTIC).set_ease(Tween.EASE_OUT)
	await player.lower_arms()
	Audio.sfx("happy", -4.0)
	GameState.set_flag("p1_tuberia_arreglada")
	GameState.add_album("p1_tuberia")
	await say("P1_MAQUINAS_ARREGLADA")
	companion.celebrate()
	await say("P1_MAQUINAS_TUERCA_APLAUDE", "TUERCA")
	progress()


# ------------------------------------------------------------- puzle 3
func _next_size() -> String:
	for s in SIZES:
		if not _f("p1_pila_" + s):
			return s
	return ""


func _motor() -> void:
	if not _f("p1_tuberia_arreglada"):
		await say("P1_MAQUINAS_MOTOR_VAPOR")
		return
	if _f("p1_motor_en_marcha"):
		Audio.sfx("clank", -8.0)
		return
	await say("P1_MAQUINAS_MOTOR_PILAS")
	await say("P1_MAQUINAS_PILAS")


func _pila(size: String) -> void:
	if not _f("p1_tuberia_arreglada"):
		await say("P1_MAQUINAS_MOTOR_VAPOR")
		return
	var shelf: Sprite2D = get_node("%Pila_" + size)
	await player.reach("medio", 0.1)
	player.lower_arms()
	Audio.sfx("pickup", -6.0)
	shelf.visible = false
	player.hold(shelf.texture)
	await player.walk_to(Vector2(1420, 945))
	player.set_facing(1)
	await player.reach("medio", 0.2)
	var want := _next_size()
	if size != want:
		# no encaja: «boing» simpático y la pila vuelve a su sitio
		Audio.sfx("boing", -2.0)
		player.hold(null)
		await player.lower_arms()
		await _fly_back(shelf, player.global_position + Vector2(40, -200))
		await _say_once("P1_MAQUINAS_NO_ENCAJA")
		Hints.wrong()
		return
	player.hold(null)
	var slot: Sprite2D = get_node("%Hueco_" + size)
	slot.visible = true
	slot.scale = Vector2(1.2, 1.2)
	create_tween().tween_property(slot, "scale", Vector2.ONE, 0.25).set_trans(Tween.TRANS_BACK)
	Audio.sfx("clank", -4.0)
	Audio.sfx("sparkle", -8.0)
	GameState.set_flag("p1_pila_" + size)
	hotspot("Pila_" + size).enabled = false
	await player.lower_arms()
	if _next_size() == "":
		await _motor_arranca()
	else:
		progress()


func _fly_back(shelf: Sprite2D, from: Vector2) -> void:
	var to := shelf.global_position
	shelf.global_position = from
	shelf.visible = true
	var tw := create_tween()
	tw.tween_property(shelf, "global_position", to, 0.6).set_trans(Tween.TRANS_QUAD).set_ease(Tween.EASE_IN_OUT)
	await tw.finished


func _motor_arranca() -> void:
	Audio.sfx("motor_arranque", -2.0)
	for i in 3:
		var l: Sprite2D = get_node("%%Luz%d" % i)
		l.visible = true
		l.scale = Vector2.ZERO
		create_tween().tween_property(l, "scale", Vector2.ONE, 0.25).set_trans(Tween.TRANS_BACK)
		Audio.sfx("beep%d" % (i + 1), -6.0)
		await get_tree().create_timer(0.5, false).timeout
	# concierto de ruidos
	for sfx in ["clank", "boing", "silbato", "eructo"]:
		Audio.sfx(sfx, -8.0, 0.1)
		await _shake(%Motor)
		await get_tree().create_timer(0.25, false).timeout
	GameState.set_flag("p1_motor_en_marcha")
	GameState.add_album("p1_motor")
	create_tween().tween_property(%Luz, "color", LIT, 1.5)
	Audio.ambient("motor", -14.0)
	Audio.sfx("happy", -2.0)
	await say("P1_MAQUINAS_MOTOR")
	companion.dance(3.0)
	await player.celebrate()
	await say("P1_MAQUINAS_COMIDA", "TUERCA")
	await say("P1_MAQUINAS_A_INVERNADERO")
	progress()
	hotspot("Pasillo").pulse()


# --------------------------------------------------------------- salidas
func _salir(path: String, entry: String, to: Vector2) -> void:
	if not _f("p1_tuerca_libre"):
		player.face_towards(companion.position.x)
		await say("P1_MAQUINAS_NO_SIN_TUERCA")
		return
	Audio.sfx("puerta", -6.0)
	companion_free = false
	companion.walk_to(clamp_to_walk(to + Vector2(-120.0 * signf(to.x - player.position.x), 10)))
	await player.walk_to(to)
	Scenes.change_to(path, entry)


# -------------------------------------------------------------- juguetes
func _caldera() -> void:
	if _burp_busy:
		return
	_burp_busy = true
	var c: Node2D = %Caldera
	var tw := create_tween()
	tw.tween_property(c, "scale", Vector2(1.06, 0.94), 0.25).set_trans(Tween.TRANS_SINE)
	tw.tween_property(c, "scale", Vector2(0.96, 1.06), 0.12)
	tw.tween_property(c, "scale", Vector2.ONE, 0.3).set_trans(Tween.TRANS_ELASTIC)
	await get_tree().create_timer(0.3, false).timeout
	Audio.sfx("eructo", -2.0, 0.1)
	var puff := CPUParticles2D.new()
	puff.texture = load("res://assets/art/parte1/vapor.svg")
	puff.position = Vector2(0, -540)
	puff.one_shot = true
	puff.explosiveness = 0.8
	puff.amount = 10
	puff.lifetime = 1.2
	puff.direction = Vector2(0, -1)
	puff.spread = 30.0
	puff.initial_velocity_min = 60.0
	puff.initial_velocity_max = 120.0
	puff.scale_amount_min = 0.8
	puff.scale_amount_max = 1.4
	puff.color = Color(0.7, 0.7, 0.7, 0.7)
	c.add_child(puff)
	puff.emitting = true
	puff.finished.connect(puff.queue_free)
	if not _said.has("P1_MAQUINAS_CALDERA"):
		player.face_towards(c.position.x)
		await _say_once("P1_MAQUINAS_CALDERA")
	if tw.is_running():
		await tw.finished
	_burp_busy = false


func _gato() -> void:
	if _cat_busy:
		return
	_cat_busy = true
	Audio.sfx("ronroneo", -3.0)
	var body: Sprite2D = %Cuerpo
	var tw := create_tween()
	tw.tween_property(body, "scale", Vector2(1.15, 0.85), 0.5).set_trans(Tween.TRANS_SINE)
	tw.parallel().tween_property(%Cola, "rotation", -0.8, 0.5)
	tw.tween_property(body, "scale", Vector2(0.95, 1.05), 0.3).set_trans(Tween.TRANS_SINE)
	tw.tween_property(body, "scale", Vector2.ONE, 0.3)
	tw.parallel().tween_property(%Cola, "rotation", 0.0, 0.5)
	await _say_once("P1_MAQUINAS_GATO")
	if tw.is_running():
		await tw.finished
	_cat_busy = false


func _botones() -> void:
	await player.reach("alto", 0.0)
	var sounds := ["boing", "hmm", "bubble", "giggle", "clank", "magia"]
	Audio.sfx(sounds[_buttons_n % sounds.size()], -4.0)
	_buttons_n += 1
	var p: Sprite2D = %PanelBotones
	p.modulate = Color(1.5, 1.4, 1.1)
	create_tween().tween_property(p, "modulate", Color.WHITE, 0.4)
	await player.lower_arms()
	if _buttons_n == 3:
		await _say_once("P1_MAQUINAS_BOTONES")


func _silbato() -> void:
	if _whistle_busy:
		return
	_whistle_busy = true
	await player.reach("alto", 0.0)
	var tw := create_tween()
	tw.tween_property(%VolanteRojo, "rotation", TAU, 0.6)
	Audio.sfx("silbato", -4.0)
	var puff := CPUParticles2D.new()
	puff.texture = load("res://assets/art/parte1/vapor.svg")
	puff.position = Vector2(1300, 80)
	puff.one_shot = true
	puff.amount = 16
	puff.lifetime = 1.0
	puff.explosiveness = 0.3
	puff.direction = Vector2(0, 1)
	puff.spread = 40.0
	puff.initial_velocity_min = 80.0
	puff.initial_velocity_max = 160.0
	puff.color = Color(1, 1, 1, 0.7)
	add_child(puff)
	puff.emitting = true
	puff.finished.connect(puff.queue_free)
	await player.lower_arms()
	%VolanteRojo.rotation = 0.0
	if companion and _f("p1_tuerca_libre"):
		companion.hop(50.0)
	_whistle_busy = false


# ---------------------------------------------------------------- pistas
func _hint_state() -> String:
	if not _f("p1_tuerca_libre"):
		return "aceitar" if GameState.has_item("aceitera") else "aceitera"
	if not _f("p1_tuberia_arreglada"):
		if GameState.has_item("llave"):
			return "tuberia"
		return "caja"
	if not _f("p1_motor_en_marcha"):
		return "pilas"
	return "pasillo"


func hint(level: int) -> void:
	if busy or Dialogue.active:
		return
	busy = true
	var state := _hint_state()
	var spot: String = {"aceitera": "Aceitera", "aceitar": "TuercaSentado", "caja": "Caja",
			"tuberia": "Tuberia", "pilas": "Pila_" + _next_size(), "pasillo": "Pasillo"}[state]
	match level:
		1:
			await hotspot(spot).pulse()
		2:
			var icon: Texture2D  # solo el del estado actual (con todas las pilas puestas no hay «siguiente»)
			match state:
				"aceitera", "aceitar":
					icon = Items.icon("aceitera")
				"caja", "tuberia":
					icon = Items.icon("llave")
				"pilas":
					icon = load("res://assets/art/parte1/pila_%s.svg" % _next_size())
				"pasillo":
					icon = load("res://assets/art/parte1/pasillo.svg")
			var keys := {"aceitera": "P1_MAQUINAS_PISTA_ACEITE", "aceitar": "P1_MAQUINAS_PISTA_ACEITAR",
					"caja": "P1_MAQUINAS_PISTA_CAJA", "tuberia": "P1_MAQUINAS_PISTA_TUBERIA",
					"pilas": "P1_MAQUINAS_PILAS", "pasillo": "P1_MAQUINAS_A_INVERNADERO"}
			player.think(icon, 4.0)
			await say(keys[state])
		3:
			# las pistas de nivel 3 las da Tuerca
			hotspot(spot).pulse()
			var x := hotspot(spot).global_position.x
			if state in ["aceitera", "aceitar"]:
				companion.glance(x)
				Audio.sfx("hmm", -4.0)
				await _tuerca_creak()
			elif state == "pilas":
				companion_free = false
				await say("P1_MAQUINAS_PISTA_CONTAR", "TUERCA")
				await companion.point(x)
				companion_free = true
			else:
				companion_free = false
				Audio.sfx("beep2", -6.0)
				await companion.point(x)
				companion_free = true
	busy = false


# ------------------------------------------------------------------ demo
## Paso propio: "pilas" coloca las tres pilas en orden.
func demo_step(step: String) -> bool:
	if step != "pilas":
		return false
	for s in SIZES:
		await activate(hotspot("Pila_" + s))
	return true
