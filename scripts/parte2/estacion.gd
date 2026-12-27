extends Scenario
## P2E2 — La estación de servicio, por fuera (docs/historia.md).
##
## Puzle 1: coger el cepillo largo del túnel de lavado → tocar cada panel solar: Tuerca estira
##          los brazos y lo limpia. Con los tres limpios vuelve la luz y se abre la puerta (P2E3).
## Puzle 2: dar golpecitos a los tanques: los vacíos suenan «booong»; el amarillo (★), «plof», y
##          por su ventanita se ve el combustible. Se puede hacer en cualquier momento.
## Puzle 3: con las tuberías conectadas (P2E3) el surtidor se enciende: coger la manguera → tocar
##          la nave. Gasolin regala a Tuerca una luz de colores y la nave despega.
##
## Banderas: p2_estacion_vista, p2_cepillo_cogido, p2_panel<i>_limpio, p2_estacion_luz,
##           p2_tanque_encontrado, p2_manguera_cogida, p2_deposito_lleno, tuerca_luz_colores.
##           De P2E3: p2_gasolin_despierto, p2_tuberias_conectadas.

const SHIP_READY_PRIORITY := 4  # más que la zona de toque de Tuerca (3)
const TIENDA := "res://scenes/parte2/tienda.tscn"
const DESPEGUE := "res://scenes/parte2/despegue.tscn"
const GOOD_TANK := 1
const DARK := Color(0.78, 0.78, 0.86)
const LIT := Color(1, 1, 1)
const DOOR_OPEN := 56.0
## Punto de la manguera en el surtidor y tapa del depósito de la nave (mundo).
const HOSE_FROM := Vector2(1076, 700)
## Colores de la luz que Gasolin regala a Tuerca (rojo, amarillo, azul).
const GIFT_COLORS: Array[Color] = [Color("c0442e"), Color("e9c46a"), Color("3f7fb8")]

var _said := {}
var _wash_speed := 0.0
var _doll_busy := false
var _star_busy := false
var _door_x := {}
var _mark: Sprite2D


## En la Parte 2 Tuerca siempre acompaña a Duna (sin él no se pueden limpiar los paneles).
func _ready() -> void:
	GameState.set_flag(COMPANION_FLAG)
	super._ready()


func _f(flag: String) -> bool:
	return GameState.has_flag(flag)


func _clean(i: int) -> bool:
	return _f("p2_panel%d_limpio" % i)


func _all_clean() -> bool:
	return _clean(0) and _clean(1) and _clean(2)


# ------------------------------------------------------------ estado visual
func update_visuals() -> void:
	var lit := _f("p2_estacion_luz")
	%Luz.color = LIT if lit else DARK
	%LetreroLuces.visible = lit
	for i in 3:
		get_node("%%Polvo%d" % i).visible = not _clean(i)
		get_node("%%Panel%d" % i).modulate = Color(1.15, 1.15, 1.2) if _clean(i) else Color.WHITE
	if _door_x.is_empty():
		_door_x = {"izq": %PuertaIzq.position.x, "der": %PuertaDer.position.x}
	%PuertaIzq.position.x = _door_x.izq - (DOOR_OPEN if lit else 0.0)
	%PuertaDer.position.x = _door_x.der + (DOOR_OPEN if lit else 0.0)
	# el cepillo vuelve a su sitio cuando ya no hace falta
	%Cepillo.visible = not _f("p2_cepillo_cogido") or _all_clean()
	hotspot("Cepillo").enabled = not _f("p2_cepillo_cogido")
	var connected := _f("p2_tuberias_conectadas")
	%PantallaSurtidor.visible = connected
	%Manguera.visible = not GameState.has_item("manguera")
	%Gasolin.visible = connected
	hotspot("Gasolin").enabled = %Gasolin.visible
	_update_ship_priority()
	_update_mark()


## Cuando ya toca ir a la nave (con la manguera o con el depósito lleno), la nave gana a lo que tiene
## delante: Tuerca, el muñeco y Blub tapan buena parte de ella y no debe costar encontrarla.
func _update_ship_priority() -> void:
	var ready := GameState.has_item("manguera") or _f("p2_deposito_lleno")
	hotspot("Nave").pick_priority = SHIP_READY_PRIORITY if ready else 0


func _update_mark() -> void:
	if not _f("p2_tanque_encontrado"):
		return
	if _mark == null:
		_mark = Sprite2D.new()
		_mark.texture = load("res://assets/art/comun/chispa.svg")
		_mark.material = CanvasItemMaterial.new()
		(_mark.material as CanvasItemMaterial).blend_mode = CanvasItemMaterial.BLEND_MODE_ADD
		_mark.position = (%Tanque1 as Node2D).position + Vector2(30, -240)
		add_child(_mark)
		move_child(_mark, %Tanque1.get_index() + 1)
	%Tanque1.modulate = Color(1.12, 1.1, 1.0)


func _process(delta: float) -> void:
	super._process(delta)
	var t := Time.get_ticks_msec() / 1000.0
	for i in 2:
		var r: Sprite2D = get_node("%%Rodillo%d" % i)
		var rect := r.region_rect
		rect.position.y = fposmod(rect.position.y + delta * (20.0 + _wash_speed) * (1.0 if i == 0 else -1.0), 120.0)
		r.region_rect = rect
	(%Liquido as Sprite2D).offset.y = sin(t * 2.4) * 2.0
	if not _doll_busy:
		var amp := 0.09 if _f("p2_estacion_luz") else 0.03
		%Muneco.rotation = sin(t * 2.6) * amp
		%Muneco.scale = Vector2(1.0, 1.0 + sin(t * 5.2) * (0.03 if amp > 0.05 else 0.0))
	if not _star_busy:
		%EstrellaColgando.rotation = 0.5 + sin(t * 1.3) * 0.06
	if _mark:
		_mark.scale = Vector2.ONE * (0.8 + 0.2 * sin(t * 3.0))
	if %LetreroLuces.visible:
		%LetreroLuces.modulate.a = 0.8 + 0.2 * sin(t * 2.0)


func _say_once(key: String, speaker := "DUNA") -> void:
	if _said.has(key):
		return
	_said[key] = true
	await say(key, speaker)


func _tuerca_says(key: String) -> void:
	if companion:
		await say(key, "TUERCA")


# --------------------------------------------------------------- entrada
func enter() -> void:
	if _f("p2_estacion_vista"):
		return
	# la nave aterriza sin combustible: «puf-puf»
	var nave: Node2D = %Nave
	var base := nave.position
	nave.position = base + Vector2(-60, -420)
	player.modulate.a = 0.0
	if companion:
		companion.modulate.a = 0.0
	Audio.sfx("petardeo", -2.0)
	var tw := create_tween()
	tw.tween_property(nave, "position", base + Vector2(0, -20), 1.6).set_trans(Tween.TRANS_SINE).set_ease(Tween.EASE_OUT)
	tw.tween_property(nave, "position", base, 0.25).set_trans(Tween.TRANS_BOUNCE).set_ease(Tween.EASE_OUT)
	await tw.finished
	Audio.sfx("golpe", -6.0)
	await get_tree().create_timer(0.3, false).timeout
	tw = create_tween().set_parallel(true)
	tw.tween_property(player, "modulate:a", 1.0, 0.4)
	if companion:
		tw.tween_property(companion, "modulate:a", 1.0, 0.4)
	await tw.finished
	await say("P2_ESTACION_LLEGADA")
	# el letrero intenta encenderse y se apaga
	var sign: Sprite2D = %LetreroLuces
	for k in 2:
		sign.visible = true
		await get_tree().create_timer(0.15, false).timeout
		sign.visible = false
		await get_tree().create_timer(0.25, false).timeout
	Audio.sfx("apagon", -8.0)
	await say("P2_ESTACION_VACIA")
	if companion:
		companion_free = false
		await say("P2_ESTACION_POLVO", "TUERCA")
		await companion.point(hotspot("Panel0").global_position.x)
		companion_free = true
	GameState.set_flag("p2_estacion_vista")
	progress()


func interact(h: Hotspot) -> void:
	match h.name:
		"Cepillo":
			await _cepillo()
		"Puerta":
			await _puerta()
		"Surtidor", "Manguera":
			await _manguera()
		"Nave":
			await _nave()
		"Gasolin":
			await _gasolin()
		"Tunel":
			await _tunel()
		"Muneco":
			_muneco()
		"Blub":
			_blub()
		"Letrero":
			_letrero()
		_:
			if h.name.begins_with("Panel"):
				await _panel(int(h.name.trim_prefix("Panel")))
			elif h.name.begins_with("Tanque"):
				await _tanque(int(h.name.trim_prefix("Tanque")))


# ------------------------------------------------------- puzle 1: paneles
func _cepillo() -> void:
	await player.reach("medio", 0.1)
	player.lower_arms()
	await pick_up("cepillo", %Cepillo)
	GameState.set_flag("p2_cepillo_cogido")
	await say("P2_ESTACION_CEPILLO")
	progress()


func _panel(i: int) -> void:
	if _clean(i):
		Audio.sfx("sparkle", -8.0)
		return
	player.look_up(true)
	await get_tree().create_timer(0.3, false).timeout
	player.look_up(false)
	if not GameState.has_item("cepillo"):
		await _say_once("P2_ESTACION_PANELES")
		await player.think(Items.icon("cepillo"))
		return
	if companion == null:
		await say("P2_ESTACION_PISTA_CEPILLO")
		return
	companion_free = false
	if not _said.has("estira"):
		_said["estira"] = true
		await say("P2_ESTACION_NO_LLEGO")
		await say("P2_ESTACION_TUERCA_ESTIRA", "TUERCA")
	# Tuerca se pone debajo del panel con el cepillo
	var panel: Sprite2D = get_node("%%Panel%d" % i)
	var spot := clamp_to_walk(Vector2(panel.global_position.x + 30.0, 900.0))
	await companion.walk_to(spot)
	companion.set_facing(-1)
	await _stretch_and_clean(i)
	GameState.set_flag("p2_panel%d_limpio" % i)
	if _all_clean():
		GameState.remove_item("cepillo")
		await _luz()
	else:
		await say("P2_ESTACION_LIMPIO", "TUERCA")
		progress()
	companion_free = true


## Tuerca estira el brazo (como un muelle) hasta el tejado y frota el panel.
func _stretch_and_clean(i: int) -> void:
	var arm: Sprite2D = companion.arm_front
	var hand: Sprite2D = companion.hand
	var dust: Sprite2D = get_node("%%Polvo%d" % i)
	companion.hold(Items.icon("cepillo"))
	if hand:
		hand.flip_v = true
	companion._arms_busy = true
	var shoulder := arm.global_position
	var reach := (shoulder.y - dust.global_position.y) / companion.scale.y
	var stretch := maxf(1.0, (reach - 100.0) / 112.0)
	Audio.sfx("creak", -6.0)
	var tw := create_tween()
	tw.tween_property(arm, "rotation", -PI, 0.35).set_trans(Tween.TRANS_BACK)
	tw.tween_property(arm, "scale:y", stretch, 0.6).set_trans(Tween.TRANS_ELASTIC).set_ease(Tween.EASE_OUT)
	if hand:
		tw.parallel().tween_property(hand, "scale:y", 0.8 / stretch, 0.6).set_trans(Tween.TRANS_ELASTIC) \
				.set_ease(Tween.EASE_OUT)
	await tw.finished
	Audio.sfx("frotar", -4.0)
	_dust_fall(dust.global_position)
	tw = create_tween()
	for k in 4:
		tw.tween_property(arm, "rotation", -PI + 0.12, 0.13)
		tw.tween_property(arm, "rotation", -PI - 0.12, 0.13)
	tw.parallel().tween_property(dust, "modulate:a", 0.0, 1.0)
	await tw.finished
	dust.visible = false
	dust.modulate.a = 1.0
	var panel: Sprite2D = get_node("%%Panel%d" % i)
	Audio.sfx("sparkle", -4.0)
	panel.modulate = Color(1.6, 1.6, 1.4)
	create_tween().tween_property(panel, "modulate", Color(1.15, 1.15, 1.2), 0.8)
	tw = create_tween().set_parallel(true)
	tw.tween_property(arm, "scale:y", 1.0, 0.4).set_trans(Tween.TRANS_BACK)
	if hand:
		tw.tween_property(hand, "scale:y", 0.8, 0.4)
	await tw.finished
	if hand:
		hand.flip_v = false
	if _count_clean() == 2:  # era el último: Tuerca deja el cepillo
		companion.hold(null)
	await companion.lower_arms()


func _count_clean() -> int:
	return int(_clean(0)) + int(_clean(1)) + int(_clean(2))


func _dust_fall(at: Vector2) -> void:
	var p := CPUParticles2D.new()
	p.texture = load("res://assets/art/comun/brillo.svg")
	p.position = at
	p.amount = 40
	p.lifetime = 1.4
	p.one_shot = true
	p.explosiveness = 0.3
	p.emission_shape = CPUParticles2D.EMISSION_SHAPE_RECTANGLE
	p.emission_rect_extents = Vector2(60, 25)
	p.direction = Vector2(0, 1)
	p.spread = 30.0
	p.gravity = Vector2(0, 220)
	p.initial_velocity_min = 20.0
	p.initial_velocity_max = 80.0
	p.scale_amount_min = 0.12
	p.scale_amount_max = 0.25
	var g := Gradient.new()
	g.set_color(0, Color(0.95, 0.6, 0.7, 0.9))
	g.add_point(0.5, Color(0.9, 0.8, 0.4, 0.8))
	g.set_color(g.get_point_count() - 1, Color(0.5, 0.7, 0.3, 0.0))
	p.color_ramp = g
	add_child(p)
	p.emitting = true
	p.finished.connect(p.queue_free)


func _luz() -> void:
	GameState.set_flag("p2_estacion_luz")
	GameState.add_album("p2_estacion_luz")
	Audio.sfx("encendido", -2.0)
	create_tween().tween_property(%Luz, "color", LIT, 1.0)
	await get_tree().create_timer(0.6, false).timeout
	%LetreroLuces.visible = true
	Audio.sfx("whoosh", -6.0)
	var tw := create_tween().set_parallel(true)
	tw.tween_property(%PuertaIzq, "position:x", _door_x.izq - DOOR_OPEN, 0.6).set_trans(Tween.TRANS_SINE)
	tw.tween_property(%PuertaDer, "position:x", _door_x.der + DOOR_OPEN, 0.6).set_trans(Tween.TRANS_SINE)
	await tw.finished
	%Cepillo.visible = true
	if companion:
		companion.hop(30.0)
	await player.celebrate()
	await say("P2_ESTACION_LUZ")
	progress()


# ------------------------------------------------------- puzle 2: tanques
func _tanque(i: int) -> void:
	await _say_once("P2_ESTACION_TANQUES")
	var tank: Sprite2D = get_node("%%Tanque%d" % i)
	await player.reach("medio", 0.0)
	for k in 2:
		Audio.sfx("tap", -2.0)
		var tw := create_tween()
		tw.tween_property(tank, "scale", Vector2(1.03, 0.98), 0.06)
		tw.tween_property(tank, "scale", Vector2.ONE, 0.1)
		await tw.finished
	player.lower_arms()
	var good := i == GOOD_TANK
	Audio.sfx("plof" if good else "booong", -2.0)
	var wobble := create_tween()
	for a in [0.02, -0.015, 0.01, 0.0]:
		wobble.tween_property(tank, "rotation", a * (0.4 if good else 1.0), 0.12)
	await get_tree().create_timer(0.4, false).timeout
	if companion:
		companion.face_towards(tank.global_position.x)
	await _tuerca_says("P2_ESTACION_PLOF" if good else "P2_ESTACION_BOOONG")
	if not good:
		return
	if not _f("p2_tanque_encontrado"):
		GameState.set_flag("p2_tanque_encontrado")
		_update_mark()
		Audio.sfx("sparkle", -6.0)
		await say("P2_ESTACION_TANQUE_BUENO")
		progress()


# ---------------------------------------------- puzle 3: repostar y final
func _manguera() -> void:
	if _f("p2_deposito_lleno"):
		Audio.sfx("tap", -8.0)
		return
	if not _f("p2_tuberias_conectadas"):
		Audio.sfx("tap", -6.0)
		await say("P2_ESTACION_SURTIDOR_APAGADO")
		return
	if GameState.has_item("manguera"):
		return
	await player.reach("medio", 0.1)
	player.lower_arms()
	await pick_up("manguera", %Manguera)
	GameState.set_flag("p2_manguera_cogida")
	_update_ship_priority()
	await say("P2_ESTACION_MANGUERA")
	progress()


func _nave() -> void:
	if _f("p2_deposito_lleno"):
		# la partida se cerró tras repostar, antes de despegar: se retoma la despedida
		await _despedida()
		return
	if not GameState.has_item("manguera"):
		await say("P2_ESTACION_NAVE")
		if _f("p2_tuberias_conectadas"):
			await player.think(Items.icon("manguera"))
		return
	await _repostar()


func _repostar() -> void:
	var tapa: Node2D = %Tapa
	var to := tapa.global_position
	var line: Line2D = %Manguerazo
	line.clear_points()
	for k in 13:
		var t := float(k) / 12.0
		var p := HOSE_FROM.lerp(to, t) + Vector2(0, sin(t * PI) * 130.0)
		line.add_point(p)
	line.visible = true
	GameState.remove_item("manguera")
	await player.reach("medio", 0.0)
	Audio.sfx("glugluglu", -2.0)
	var nave: Node2D = %Nave
	var tw := create_tween()
	for k in 6:
		tw.tween_property(tapa, "scale", Vector2(1.15, 1.15), 0.2)
		tw.tween_property(tapa, "scale", Vector2.ONE, 0.2)
	tw.parallel().tween_property(nave, "position:y", nave.position.y - 4.0, 1.2).set_trans(Tween.TRANS_SINE)
	await tw.finished
	create_tween().tween_property(nave, "position:y", nave.position.y + 4.0, 0.4)
	line.visible = false
	%Manguera.visible = true
	await player.lower_arms()
	GameState.set_flag("p2_deposito_lleno")
	GameState.add_album("p2_repostar")
	Audio.sfx("happy", -4.0)
	await player.celebrate()
	await say("P2_ESTACION_LLENAR")
	progress()
	await _despedida()


func _despedida() -> void:
	busy = true
	companion_free = false
	var gas: Character = %Gasolin
	if companion:
		var spot := clamp_to_walk(companion.position + Vector2(-170 if companion.position.x > 400 else 170, 10))
		await gas.walk_to(spot)
		gas.face_towards(companion.position.x)
		companion.face_towards(gas.position.x)
	await say("P2_GASOLIN_REGALO", "GASOLIN")
	if companion:
		await _gift_flies(gas, companion)
		await say("P2_TUERCA_LUZ", "TUERCA")
		companion.hop(40.0)
	GameState.set_flag("tuerca_luz_colores")
	GameState.add_album("p2_regalo")
	await say("P2_GASOLIN_ADIOS", "GASOLIN")
	player.face_towards(gas.position.x)
	await say("P2_ESTACION_DESPEDIDA")
	# todos a la nave
	var door := clamp_to_walk(Vector2(640, 900))
	if companion:
		companion.walk_to(door + Vector2(60, 0))
	await player.walk_to(door)
	var tw := create_tween().set_parallel(true)
	tw.tween_property(player, "modulate:a", 0.0, 0.5)
	if companion:
		tw.tween_property(companion, "modulate:a", 0.0, 0.5)
	await tw.finished
	Scenes.change_to(DESPEGUE)


func _gift_flies(from: Character, to: Character) -> void:
	var gift := Sprite2D.new()
	gift.texture = load("res://assets/art/parte2/luz_colores.svg")
	gift.position = from.global_position + Vector2(0, -220)
	add_child(gift)
	await from.reach("medio", 0.2)
	from.lower_arms()
	Audio.sfx("magia", -4.0)
	var chest := to.chest as Node2D
	var target: Vector2 = chest.global_position if chest else to.global_position + Vector2(0, -150)
	var tw := create_tween()
	tw.tween_property(gift, "position", target + Vector2(0, -80), 0.5).set_trans(Tween.TRANS_SINE)
	tw.tween_property(gift, "position", target, 0.3)
	tw.parallel().tween_property(gift, "scale", Vector2(0.4, 0.4), 0.3)
	await tw.finished
	gift.queue_free()
	if chest:
		for k in 6:
			chest.modulate = Color(GIFT_COLORS[k % 3], 1.0)
			Audio.sfx("beep%d" % (k % 3 + 1), -6.0)
			await get_tree().create_timer(0.3, false).timeout


func _gasolin() -> void:
	var gas: Character = %Gasolin
	gas.hop(20.0)
	Audio.sfx("bubble", -6.0)
	await say("P2_GASOLIN_CHARLA", "GASOLIN")


# --------------------------------------------------------------- salidas
func _puerta() -> void:
	if not _f("p2_estacion_luz"):
		Audio.sfx("tap", -4.0)
		await say("P2_ESTACION_PUERTA_CERRADA")
		await player.think(load("res://assets/art/parte2/panel_solar.svg"))
		return
	Audio.sfx("whoosh", -8.0)
	companion_free = false
	if companion:
		companion.walk_to(clamp_to_walk(Vector2(1560, 890)))
	await player.walk_to(Vector2(1630, 885))
	Scenes.change_to(TIENDA, "DesdeEstacion")


# -------------------------------------------------------------- juguetes
func _tunel() -> void:
	_wash_speed = 260.0
	Audio.sfx("frotar", -6.0)
	Audio.sfx("whoosh", -10.0)
	if companion == null:
		await get_tree().create_timer(1.2, false).timeout
		_wash_speed = 0.0
		return
	companion_free = false
	var back := companion.position
	await companion.walk_to(clamp_to_walk(Vector2(150, 900)))
	_foam(Vector2(150, 760))
	Audio.sfx("bubble", -4.0)
	await companion.shake_head()
	Audio.sfx("sparkle", -4.0)
	companion.modulate = Color(1.5, 1.5, 1.4)
	create_tween().tween_property(companion, "modulate", Color.WHITE, 1.5)
	await companion.walk_to(back)
	_wash_speed = 0.0
	await _say_once("P2_ESTACION_TUNEL", "TUERCA")
	companion_free = true


func _foam(at: Vector2) -> void:
	var p := CPUParticles2D.new()
	p.texture = load("res://assets/art/comun/brillo.svg")
	p.position = at
	p.amount = 36
	p.lifetime = 1.3
	p.one_shot = true
	p.explosiveness = 0.5
	p.emission_shape = CPUParticles2D.EMISSION_SHAPE_RECTANGLE
	p.emission_rect_extents = Vector2(90, 100)
	p.direction = Vector2(0, -1)
	p.spread = 60.0
	p.gravity = Vector2(0, -40)
	p.initial_velocity_min = 20.0
	p.initial_velocity_max = 60.0
	p.scale_amount_min = 0.2
	p.scale_amount_max = 0.45
	p.color = Color(0.85, 0.95, 1.0, 0.7)
	add_child(p)
	p.emitting = true
	p.finished.connect(p.queue_free)


func _muneco() -> void:
	if _doll_busy:
		return
	_doll_busy = true
	var doll: Sprite2D = %Muneco
	Audio.sfx("whoosh", -6.0, 0.2)
	var tw := create_tween()
	tw.tween_property(doll, "rotation", 0.0, 0.1)
	tw.tween_property(doll, "scale", Vector2(1.2, 0.35), 0.3).set_trans(Tween.TRANS_SINE)
	tw.tween_interval(0.25)
	tw.tween_property(doll, "scale", Vector2.ONE, 0.8).set_trans(Tween.TRANS_ELASTIC).set_ease(Tween.EASE_OUT)
	await tw.finished
	Audio.sfx("giggle", -10.0, 0.2)
	_doll_busy = false


func _blub() -> void:
	Audio.sfx("bubble", -4.0)
	Audio.sfx("giggle", -10.0, 0.2)
	var p := CPUParticles2D.new()
	p.texture = load("res://assets/art/comun/brillo.svg")
	p.position = hotspot("Blub").global_position
	p.amount = 12
	p.lifetime = 1.0
	p.one_shot = true
	p.explosiveness = 0.6
	p.direction = Vector2(0, -1)
	p.spread = 35.0
	p.gravity = Vector2(0, -60)
	p.initial_velocity_min = 30.0
	p.initial_velocity_max = 70.0
	p.scale_amount_min = 0.15
	p.scale_amount_max = 0.3
	p.color = Color(0.8, 0.95, 1.0, 0.8)
	add_child(p)
	p.emitting = true
	p.finished.connect(p.queue_free)
	if not busy and not Dialogue.active and not _said.has("P2_ESTACION_BLUB"):
		busy = true
		await _say_once("P2_ESTACION_BLUB")
		busy = false


func _letrero() -> void:
	if _star_busy:
		return
	_star_busy = true
	Audio.sfx("clank", -10.0, 0.2)
	var star: Sprite2D = %EstrellaColgando
	var tw := create_tween()
	for a in [-0.5, 0.9, 0.1, 0.6, 0.4, 0.5]:
		tw.tween_property(star, "rotation", a, 0.22).set_trans(Tween.TRANS_SINE)
	await tw.finished
	_star_busy = false


# ---------------------------------------------------------------- pistas
func _first_dirty() -> int:
	for i in 3:
		if not _clean(i):
			return i
	return 0


func _hint_state() -> String:
	if not _f("p2_estacion_luz"):
		return "panel" if GameState.has_item("cepillo") else "cepillo"
	if not _f("p2_gasolin_despierto"):
		return "puerta"
	if not _f("p2_tanque_encontrado"):
		return "tanque"
	if not _f("p2_tuberias_conectadas"):
		return "tablero"
	if GameState.has_item("manguera"):
		return "nave"
	return "manguera"


func hint(level: int) -> void:
	if busy or Dialogue.active:
		return
	if _f("p2_deposito_lleno"):
		await hotspot("Nave").pulse()
		return
	busy = true
	var state := _hint_state()
	var spot: String = {"cepillo": "Cepillo", "panel": "Panel%d" % _first_dirty(), "puerta": "Puerta",
			"tanque": "Tanque%d" % GOOD_TANK, "tablero": "Puerta", "manguera": "Manguera", "nave": "Nave"}[state]
	match level:
		1:
			await hotspot(spot).pulse()
		2:
			var icons := {"cepillo": Items.icon("cepillo"), "panel": load("res://assets/art/parte2/panel_solar.svg"),
					"puerta": load("res://assets/art/parte2/puerta_hoja.svg"),
					"tanque": load("res://assets/art/parte2/tanque_amarillo.svg"),
					"tablero": load("res://assets/art/parte2/tablero.svg"),
					"manguera": Items.icon("manguera"), "nave": load("res://assets/art/parte2/tapa_deposito.svg")}
			var keys := {"cepillo": "P2_ESTACION_PISTA_CEPILLO", "panel": "P2_ESTACION_PISTA_PANELES",
					"puerta": "P2_ESTACION_PISTA_PUERTA", "tanque": "P2_ESTACION_TANQUES",
					"tablero": "P2_TIENDA_PISTA_TABLERO", "manguera": "P2_ESTACION_PISTA_MANGUERA",
					"nave": "P2_ESTACION_PISTA_NAVE"}
			player.think(icons[state], 4.0)
			await say(keys[state])
		3:
			hotspot(spot).pulse()
			var x := hotspot(spot).global_position.x
			if state == "nave" and %Gasolin.visible:
				await say("P2_GASOLIN_PISTA_TAPA", "GASOLIN")
				await (%Gasolin as Character).point(x)
			elif companion:
				companion_free = false
				match state:
					"panel":
						await say("P2_ESTACION_PISTA_TUERCA_PANEL", "TUERCA")
					"tanque":
						await say("P2_ESTACION_PISTA_TUERCA_TANQUE", "TUERCA")
				await companion.point(x)
				companion_free = true
			else:
				await get_tree().create_timer(0.5, false).timeout
	busy = false


# ------------------------------------------------------------------ demo
## Paso propio: "paneles" limpia los tres paneles.
func demo_step(step: String) -> bool:
	if step != "paneles":
		return false
	for i in 3:
		await activate(hotspot("Panel%d" % i))
	return true
