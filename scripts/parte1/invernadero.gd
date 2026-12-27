extends Scenario
## P1E3 — El invernadero y la escotilla (docs/historia.md).
##
## Puzle 1: coger la regadera → regar la planta → abrir la persiana (necesita la energía del
##          motor, P1E2): la planta crece y da tres frutas → cogerlas.
## Puzle 2: bajar las palancas de los amarres en orden 1, 2, 3 mientras Tuerca cuenta. Solo
##          funcionan con rumbo (P1E1), motor (P1E2) y comida: entonces, ¡despegue!
##
## Banderas: p1_invernadero_visto, p1_regadera_cogida, p1_planta_regada, p1_persiana_abierta,
##           p1_planta_crecida, p1_frutas_cogidas, p1_despegue.

const MAQUINAS := "res://scenes/parte1/maquinas.tscn"
const PUENTE := "res://scenes/parte1/puente.tscn"
const DESPEGUE := "res://scenes/parte1/despegue.tscn"
const DARK := Color(0.62, 0.62, 0.7)
const LIT := Color(1, 0.98, 0.94)
const LEVER_UP := 0.0
const LEVER_DOWN := PI * 0.85
const COUNT_KEYS := ["P1_INVERNADERO_UNO", "P1_INVERNADERO_DOS", "P1_INVERNADERO_TRES"]

var _said := {}
var _levers := 0
var _bug_busy := false
var _flower_busy: Array[bool] = [false, false, false, false, false]


func _f(flag: String) -> bool:
	return GameState.has_flag(flag)


func _power() -> bool:
	return _f("p1_motor_en_marcha")


# ------------------------------------------------------------ estado visual
func update_visuals() -> void:
	%Luz.color = LIT if _power() else DARK
	%Regadera.visible = not _f("p1_regadera_cogida")
	hotspot("Regadera").enabled = %Regadera.visible
	var open := _f("p1_persiana_abierta")
	%Persiana.scale.y = 0.08 if open else 1.0
	%RayoLuz.visible = open
	var grown := _f("p1_planta_crecida")
	%Mustia.visible = not grown
	%Crecida.visible = grown
	for i in 3:
		get_node("%%Fruta%d" % i).visible = grown and not _f("p1_frutas_cogidas")
	for i in 3:
		get_node("%%Palanca%d" % i).rotation = LEVER_UP
	if _power():
		Audio.ambient("motor", -22.0)


func _process(delta: float) -> void:
	super._process(delta)
	var t := Time.get_ticks_msec() / 1000.0
	if %Crecida.visible:
		%Crecida.rotation = sin(t * 1.2) * 0.02
		for i in 3:
			var fr: Sprite2D = get_node("%%Fruta%d" % i)
			fr.scale = Vector2.ONE * (1.0 + 0.05 * sin(t * 3.0 + i))
	else:
		%Mustia.rotation = sin(t * 0.7) * 0.01
	for i in 5:
		if not _flower_busy[i]:
			(get_node("%%Flores/Flor%d" % i) as Node2D).rotation = sin(t * 1.5 + i * 0.9) * 0.05


func _say_once(key: String, speaker := "DUNA") -> void:
	if _said.has(key):
		return
	_said[key] = true
	await say(key, speaker)


# --------------------------------------------------------------- entrada
func enter() -> void:
	if _f("p1_invernadero_visto"):
		return
	await player.walk_to(Vector2(720, 940))
	await say("P1_INVERNADERO_HOLA")
	player.face_towards(%Planta.position.x)
	await say("P1_INVERNADERO_PLANTA_MUSTIA")
	if companion:
		await say("P1_INVERNADERO_TUERCA_PLANTA", "TUERCA")
	GameState.set_flag("p1_invernadero_visto")
	progress()


func interact(h: Hotspot) -> void:
	match h.name:
		"Regadera":
			await _regadera()
		"Planta":
			await _planta()
		"BotonPersiana":
			await _persiana()
		"Ventana":
			await _say_once("P1_INVERNADERO_VENTANA_ABIERTA" if _f("p1_persiana_abierta")
					else "P1_INVERNADERO_VENTANA")
		"Escotilla":
			await _say_once("P1_INVERNADERO_ESCOTILLA")
		"Pasillo":
			await _salir(MAQUINAS, "DesdeInvernadero", Vector2(80, 920))
		"Escalera":
			await _subir()
		"RegaderaVieja":
			await _salpicar()
		"Helecho":
			await _mariquita()
		_:
			if h.name.begins_with("Flor"):
				_flor(int(h.name.trim_prefix("Flor")))
			elif h.name.begins_with("Palanca"):
				await _palanca(int(h.name.trim_prefix("Palanca")))


# ------------------------------------------------------------- puzle 1
func _regadera() -> void:
	await player.reach("bajo", 0.1)
	player.lower_arms()
	await pick_up("regadera", %Regadera)
	GameState.set_flag("p1_regadera_cogida")
	await say("P1_INVERNADERO_REGADERA")
	progress()


func _planta() -> void:
	if _f("p1_planta_crecida"):
		if _f("p1_frutas_cogidas"):
			await _say_once("P1_INVERNADERO_PLANTA_FELIZ")
			return
		await player.reach("alto", 0.1)
		player.lower_arms()
		for i in 3:
			var fr: Sprite2D = get_node("%%Fruta%d" % i)
			fr.visible = false
			Audio.sfx("pickup", -8.0, 0.1)
		await inventory.fly_in("frutas", %Planta.global_position + Vector2(0, -260))
		GameState.set_flag("p1_frutas_cogidas")
		GameState.add_album("p1_frutas")
		await say("P1_INVERNADERO_FRUTAS")
		if companion:
			companion.hop(30.0)
		await say("P1_INVERNADERO_A_PALANCAS", "TUERCA")
		progress()
		return
	if _f("p1_planta_regada"):
		await say("P1_INVERNADERO_FALTA_LUZ")
		player.think(load("res://assets/art/parte1/boton_persiana.svg"))
		return
	if not GameState.has_item("regadera"):
		await say("P1_INVERNADERO_PLANTA_MUSTIA")
		await player.think(Items.icon("regadera"))
		return
	# regar
	player.hold(Items.icon("regadera"))
	await player.reach("medio", 0.0)
	Audio.sfx("regar", -4.0)
	_drops(%Planta.global_position + Vector2(-60, -330))
	await get_tree().create_timer(1.3, false).timeout
	player.hold(null)
	GameState.remove_item("regadera")
	await player.lower_arms()
	GameState.set_flag("p1_planta_regada")
	await say("P1_INVERNADERO_REGAR")
	if _f("p1_persiana_abierta"):
		await _crecer()
	else:
		progress()


func _drops(at: Vector2) -> void:
	var p := CPUParticles2D.new()
	p.texture = load("res://assets/art/comun/brillo.svg")
	p.position = at
	p.amount = 30
	p.lifetime = 0.8
	p.one_shot = true
	p.explosiveness = 0.1
	p.direction = Vector2(0.3, 1)
	p.spread = 12.0
	p.gravity = Vector2(0, 600)
	p.initial_velocity_min = 60.0
	p.initial_velocity_max = 140.0
	p.scale_amount_min = 0.08
	p.scale_amount_max = 0.14
	p.color = Color(0.6, 0.85, 1, 0.9)
	add_child(p)
	p.emitting = true
	p.finished.connect(p.queue_free)


func _persiana() -> void:
	await player.reach("medio", 0.1)
	player.lower_arms()
	if not _power():
		Audio.sfx("tap", -4.0)
		await say("P1_INVERNADERO_SIN_ENERGIA")
		return
	if _f("p1_persiana_abierta"):
		Audio.sfx("tap", -6.0)
		return
	Audio.sfx("beep4", -4.0)
	Audio.sfx("creak", -8.0)
	var tw := create_tween()
	tw.tween_property(%Persiana, "scale:y", 0.08, 1.4).set_trans(Tween.TRANS_SINE)
	await tw.finished
	var ray: Sprite2D = %RayoLuz
	ray.visible = true
	ray.modulate.a = 0.0
	create_tween().tween_property(ray, "modulate:a", 1.0, 0.8)
	Audio.sfx("magia", -6.0)
	GameState.set_flag("p1_persiana_abierta")
	if _f("p1_planta_regada"):
		await say("P1_INVERNADERO_LUZ")
		await _crecer()
	else:
		await say("P1_INVERNADERO_LUZ_SOLA")
		progress()


func _crecer() -> void:
	busy = true
	player.face_towards(%Planta.position.x)
	Audio.sfx("crecer", -2.0)
	var mustia: Sprite2D = %Mustia
	var crecida: Sprite2D = %Crecida
	var tw := create_tween()
	tw.tween_property(mustia, "scale", Vector2(1.1, 0.3), 0.35).set_trans(Tween.TRANS_BACK).set_ease(Tween.EASE_IN)
	await tw.finished
	mustia.visible = false
	mustia.scale = Vector2.ONE
	crecida.visible = true
	crecida.scale = Vector2(0.6, 0.2)
	tw = create_tween()
	tw.tween_property(crecida, "scale", Vector2.ONE, 0.9).set_trans(Tween.TRANS_ELASTIC).set_ease(Tween.EASE_OUT)
	await tw.finished
	for i in 3:
		var fr: Sprite2D = get_node("%%Fruta%d" % i)
		fr.visible = true
		fr.scale = Vector2.ZERO
		create_tween().tween_property(fr, "scale", Vector2.ONE, 0.3).set_trans(Tween.TRANS_BACK)
		Audio.sfx("bubble", -4.0)
		await get_tree().create_timer(0.25, false).timeout
	GameState.set_flag("p1_planta_crecida")
	await player.celebrate()
	await say("P1_INVERNADERO_CRECIO")
	progress()


# ------------------------------------------------------------- puzle 2
func _missing() -> Array[String]:
	var m: Array[String] = []
	if not _f("p1_rumbo_puesto"):
		m.append("rumbo")
	if not _f("p1_motor_en_marcha"):
		m.append("motor")
	if not _f("p1_frutas_cogidas"):
		m.append("comida")
	return m


func _palanca(i: int) -> void:
	var miss := _missing()
	if not miss.is_empty():
		await player.reach("alto", 0.1)
		Audio.sfx("clank", -6.0)
		await _wiggle(get_node("%%Palanca%d" % i))
		player.lower_arms()
		var icons := {"rumbo": load("res://assets/art/parte1/mapa.svg"),
				"motor": load("res://assets/art/parte1/motor.svg"), "comida": Items.icon("frutas")}
		if companion:
			await say("P1_INVERNADERO_FALTA_ALGO", "TUERCA")
			companion.think(icons[miss[0]], 2.5)
		else:
			await say("P1_INVERNADERO_NO_SE_MUEVE")
		await say("P1_INVERNADERO_FALTA_" + miss[0].to_upper())
		return
	var lever: Sprite2D = get_node("%%Palanca%d" % i)
	if lever.rotation > 1.0:
		return  # ya está bajada
	await player.reach("alto", 0.0)
	Audio.sfx("palanca", -2.0)
	var tw := create_tween()
	tw.tween_property(lever, "rotation", LEVER_DOWN, 0.25).set_trans(Tween.TRANS_BACK)
	player.lower_arms()
	await tw.finished
	if i != _levers:
		# fuera de orden: todas vuelven arriba y Tuerca empieza a contar otra vez
		Audio.sfx("boing", -4.0)
		await get_tree().create_timer(0.3, false).timeout
		Audio.sfx("palanca", -6.0)
		for k in 3:
			create_tween().tween_property(get_node("%%Palanca%d" % k), "rotation", LEVER_UP, 0.3) \
					.set_trans(Tween.TRANS_BACK)
		_levers = 0
		Hints.wrong()
		await say("P1_INVERNADERO_OTRA_VEZ", "TUERCA")
		return
	_levers += 1
	if companion:
		companion.hop(20.0 + 10.0 * _levers)
	await say(COUNT_KEYS[i], "TUERCA")
	if _levers == 3:
		await _despegar()
	else:
		Hints.reset()


func _wiggle(n: Node2D) -> void:
	var tw := create_tween()
	for a in [0.15, -0.1, 0.06, 0.0]:
		tw.tween_property(n, "rotation", a, 0.08)
	await tw.finished


func _despegar() -> void:
	Audio.sfx("estrella", -4.0)
	await get_tree().create_timer(0.4, false).timeout
	GameState.set_flag("p1_amarras_sueltas")
	await say("P1_INVERNADERO_DESPEGUE")
	Scenes.change_to(DESPEGUE)


# --------------------------------------------------------------- salidas
func _salir(path: String, entry: String, to: Vector2) -> void:
	Audio.sfx("puerta", -6.0)
	companion_free = false
	if companion:
		companion.walk_to(clamp_to_walk(to + Vector2(150, 10)))
	await player.walk_to(to)
	Scenes.change_to(path, entry)


func _subir() -> void:
	companion_free = false
	player.look_up(true)
	Audio.sfx("clank", -8.0)
	var tw := create_tween()
	tw.tween_property(player, "position", Vector2(360, 760), 0.6).set_trans(Tween.TRANS_QUAD)
	tw.parallel().tween_property(player, "modulate:a", 0.0, 0.6)
	await tw.finished
	Scenes.change_to(PUENTE, "DesdeInvernadero")


# -------------------------------------------------------------- juguetes
func _flor(i: int) -> void:
	if _flower_busy[i]:
		return
	_flower_busy[i] = true
	Audio.sfx("flor%d" % (i + 1), -4.0)
	var f: Node2D = get_node("%%Flores/Flor%d" % i)
	var tw := create_tween()
	tw.tween_property(f, "scale", Vector2(1.15, 0.85), 0.1)
	tw.tween_property(f, "scale", Vector2(0.9, 1.15), 0.12)
	tw.tween_property(f, "scale", Vector2.ONE, 0.3).set_trans(Tween.TRANS_ELASTIC)
	await tw.finished
	_flower_busy[i] = false


func _salpicar() -> void:
	player.hold(load("res://assets/art/parte1/regadera_vieja.svg"))
	%RegaderaVieja.visible = false
	await player.reach("medio", 0.0)
	Audio.sfx("salpicar", -2.0)
	_drops(player.global_position + Vector2(player.facing * 90.0, -230))
	await get_tree().create_timer(0.6, false).timeout
	player.hold(null)
	%RegaderaVieja.visible = true
	await player.lower_arms()
	if companion:
		Audio.sfx("beep5", -4.0)
		await companion.shake_head()
		companion.hop(30.0)
		await _say_once("P1_INVERNADERO_TUERCA_MOJADO", "TUERCA")
	else:
		await _say_once("P1_INVERNADERO_AGUJEROS")


func _mariquita() -> void:
	if _bug_busy:
		return
	_bug_busy = true
	var bug: Sprite2D = %Mariquita
	var leaf: Sprite2D = %Hoja
	Audio.sfx("whoosh", -12.0)
	var tw := create_tween()
	tw.tween_property(bug, "position", Vector2(-30, -140), 0.25)
	await tw.finished
	leaf.visible = true
	leaf.scale = Vector2(0.6, 0.6)
	create_tween().tween_property(leaf, "scale", Vector2.ONE, 0.2).set_trans(Tween.TRANS_BACK)
	bug.visible = false
	await get_tree().create_timer(1.6, false).timeout
	bug.visible = true
	leaf.visible = false
	Audio.sfx("giggle", -10.0, 0.2)
	tw = create_tween()
	tw.tween_property(bug, "position", Vector2(-40, -150), 0.3).set_trans(Tween.TRANS_BACK)
	await tw.finished
	_bug_busy = false


# ---------------------------------------------------------------- pistas
func _hint_state() -> String:
	if not _f("p1_frutas_cogidas"):
		if _f("p1_planta_crecida"):
			return "frutas"
		if not _f("p1_planta_regada"):
			return "regar" if GameState.has_item("regadera") else "regadera"
		return "persiana" if _power() else "motor"
	var miss := _missing()
	if not miss.is_empty():
		return "rumbo" if miss[0] == "rumbo" else "motor"
	return "palanca"


func hint(level: int) -> void:
	if busy or Dialogue.active:
		return
	busy = true
	var state := _hint_state()
	var spot: String = {"regadera": "Regadera", "regar": "Planta", "persiana": "BotonPersiana",
			"frutas": "Planta", "motor": "Pasillo", "rumbo": "Escalera",
			"palanca": "Palanca%d" % _levers}[state]
	match level:
		1:
			await hotspot(spot).pulse()
		2:
			var icons := {"regadera": Items.icon("regadera"), "regar": Items.icon("regadera"),
					"persiana": load("res://assets/art/parte1/boton_persiana.svg"),
					"frutas": load("res://assets/art/parte1/fruta.svg"),
					"motor": load("res://assets/art/parte1/motor.svg"),
					"rumbo": load("res://assets/art/parte1/mapa.svg"),
					"palanca": load("res://assets/art/parte1/palanca.svg")}
			var keys := {"regadera": "P1_INVERNADERO_PISTA_AGUA", "regar": "P1_INVERNADERO_PISTA_AGUA",
					"persiana": "P1_INVERNADERO_PISTA_LUZ", "frutas": "P1_INVERNADERO_PISTA_FRUTAS",
					"motor": "P1_INVERNADERO_FALTA_MOTOR", "rumbo": "P1_INVERNADERO_FALTA_RUMBO",
					"palanca": "P1_INVERNADERO_PISTA_PALANCAS"}
			player.think(icons[state], 4.0)
			await say(keys[state])
		3:
			hotspot(spot).pulse()
			if companion == null:
				await get_tree().create_timer(0.5, false).timeout
			else:
				companion_free = false
				match state:
					"regadera", "regar":
						await say("P1_INVERNADERO_PISTA_TUERCA_AGUA", "TUERCA")
					"persiana":
						await say("P1_INVERNADERO_PISTA_TUERCA_LUZ", "TUERCA")
					"palanca":
						await say("P1_INVERNADERO_PISTA_TUERCA_CONTAR", "TUERCA")
				await companion.point(hotspot(spot).global_position.x)
				companion_free = true
	busy = false


# ------------------------------------------------------------------ demo
## Paso propio: "palancas" baja las tres en orden.
func demo_step(step: String) -> bool:
	if step != "palancas":
		return false
	for i in 3:
		await activate(hotspot("Palanca%d" % i))
	return true
