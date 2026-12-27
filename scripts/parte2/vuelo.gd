extends Node2D
## P2E1 — El vuelo: simulador de pilotaje en primera persona hasta la estación de servicio.
## Diseño en docs/historia.md («P2E1 — El vuelo»); guion y reglas puras en FlightPlan.
##
## Se pilota con las flechas o con el ratón/dedo (la nave va hacia el puntero cuando está sobre el
## cristal). No se puede perder: un choque solo sacude la cabina. Los juguetes del panel se tocan
## cuando se quiera y no afectan al vuelo.
##
## Pruebas: --demo[=esquivar|quieto|raton] (piloto automático, sin pilotar, o con eventos de ratón
## que pilotan y tocan los juguetes; DEMO_OK al llegar), --rapido=<x> (acelera
## el tiempo; 3 en las demos), --desde=<tramo> (empieza en ese tramo: meteoritos, asteroides,
## basura, tormenta, llegada), --hints-fast.

const NEXT := "res://scenes/parte2/estacion.tscn"
const FIN_DEMO := "res://scenes/comun/fin_demo.tscn"
const CURSOR := preload("res://assets/art/comun/cursor.svg")
const CURSOR_ACTIVE := preload("res://assets/art/comun/cursor_activo.svg")

## Centro y semitamaño de la ventana de la cabina (ver tools/arte_vuelo.py, WIN).
const WINDOW_CENTER := Vector2(960, 380)
const WINDOW_HALF := Vector2(800, 300)
## Por debajo de esta línea está el panel: ahí el ratón no pilota.
const DASH_Y := 700.0
## Navecita del panel: de la estrella a la gota de la ruta.
const ROUTE_X := Vector2(790, 1120)
## Segundos que dura la ayuda (flecha grande) tras un choque o una pista.
const HELP_TIME := 15.0
## Mínimo entre dos frases de «¡Uy!» tras chocar.
const HIT_LINE_GAP := 12.0

const TEXTURES := {
	FlightPlan.Kind.METEOR: [preload("res://assets/art/parte2/meteorito.svg")],
	FlightPlan.Kind.ASTEROID: [preload("res://assets/art/parte2/asteroide1.svg"),
		preload("res://assets/art/parte2/asteroide2.svg")],
	FlightPlan.Kind.JUNK: [preload("res://assets/art/parte2/basura_tuerca.svg"),
		preload("res://assets/art/parte2/basura_lavadora.svg"),
		preload("res://assets/art/parte2/basura_satelite.svg")],
}
## Los peligros se ven muy grandes al pasar junto a la cabina: sus SVG se importan a más resolución
## (svg/scale en los .import: meteorito ×4, asteroides y basura ×2).
const IMPORT_SCALE := {FlightPlan.Kind.METEOR: 4.0, FlightPlan.Kind.ASTEROID: 2.0, FlightPlan.Kind.JUNK: 2.0}
## Radio en píxeles del dibujo de cada peligro en su SVG (para escalarlo).
const TEXTURE_RADIUS := {
	FlightPlan.Kind.METEOR: 34.0, FlightPlan.Kind.ASTEROID: 112.0, FlightPlan.Kind.JUNK: 100.0,
}
const SEGMENT_LINES := {
	&"meteoritos": ["TUERCA", "P2_VUELO_METEORITOS"],
	&"asteroides": ["DUNA", "P2_VUELO_ASTEROIDES"],
	&"basura": ["DUNA", "P2_VUELO_BASURA"],
	&"tormenta": ["TUERCA", "P2_VUELO_TORMENTA"],
}
const HIT_LINES := [["TUERCA", "P2_VUELO_GOLPE_1"], ["DUNA", "P2_VUELO_GOLPE_2"], ["TUERCA", "P2_VUELO_GOLPE_3"]]
const POLVO := preload("res://assets/art/parte2/polvo.svg")
const CHISPA := preload("res://assets/art/comun/chispa.svg")


## Un peligro en vuelo.
class Hazard:
	var kind: int
	var pos: Vector2
	var z := 1.0
	var spin := 0.0
	var sprite: Sprite2D
	var warned := false
	var passed := false


var ship := Vector2.ZERO
## Tiempo de vuelo (s) según FlightPlan; < 0 mientras dura la entrada.
var t := -1.0
var flying := false
var hits := 0

var _hazards: Array[Hazard] = []
var _rng := RandomNumberGenerator.new()
var _next_spawn := 0.0
var _segment := -1
var _comets_done := 0
var _reserve := false
var _help_until := -1.0
var _last_hit_line := -100.0
var _hit_line := 0
var _shake := 0.0
var _vel := Vector2.ZERO
var _mouse_mode := false
var _mouse_target := Vector2.ZERO
var _steered := 0.0
var _clock := 0.0
var _toy_busy := {}
var _ending := false
var _demo := ""
var _start_at := 0.0

@onready var mundo: Node2D = %Mundo
@onready var estrellas: StarField = %Estrellas
@onready var peligros: Node2D = %Peligros
@onready var niebla: ColorRect = %Niebla
@onready var estacion: Sprite2D = %Estacion
@onready var cometa: Sprite2D = %Cometa
@onready var planeta: Sprite2D = %Planeta
@onready var cabina: Node2D = %Cabina
@onready var aguja: Sprite2D = %Aguja
@onready var luz_reserva: Sprite2D = %LuzReserva
@onready var navecita: Sprite2D = %Navecita
@onready var mando: Sprite2D = %Mando
@onready var flecha: Sprite2D = %Flecha
@onready var controles: Node2D = %Controles
@onready var luces := {
	Vector2.UP: %LuzArriba, Vector2.DOWN: %LuzAbajo, Vector2.LEFT: %LuzIzq, Vector2.RIGHT: %LuzDer,
}
@onready var juguetes: Array[Sprite2D] = [%BotonRojo, %BotonVerde, %BotonAmarillo, %Palanca, %Claxon,
		%Muneco, %Blub]


func _ready() -> void:
	_rng.seed = 2026
	_parse_cmdline()
	GameState.scenario = scene_file_path
	GameState.save_game()
	Input.set_custom_mouse_cursor(CURSOR, Input.CURSOR_ARROW, Vector2(6, 4))
	Hints.clear()
	for l: Sprite2D in luces.values():
		l.visible = false
	luz_reserva.visible = false
	flecha.visible = false
	controles.visible = false
	cometa.visible = false
	_update_panel()
	Audio.ambient("motor", -18.0)
	await get_tree().create_timer(0.6, false).timeout
	await _intro()
	_start_flight()


func _exit_tree() -> void:
	Hints.clear()
	if _demo != "":
		Engine.time_scale = 1.0


func _parse_cmdline() -> void:
	if Engine.has_meta(&"args_usados"):
		return  # solo se aplican en el primer escenario que se carga
	Engine.set_meta(&"args_usados", true)
	var args := {}
	for a in OS.get_cmdline_user_args():
		var kv := a.trim_prefix("--").split("=", true, 1)
		args[kv[0]] = kv[1] if kv.size() > 1 else ""
	if args.has("demo"):
		_demo = args["demo"] if args["demo"] != "" else "esquivar"
		GameState.save_enabled = false
		Dialogue.speed = 8.0
		Dialogue.auto_advance = true
		Engine.time_scale = 3.0
	if args.has("shot"):
		GameState.save_enabled = false
	if args.has("rapido"):
		Engine.time_scale = float(args["rapido"])
	if args.has("desde"):
		_start_at = maxf(FlightPlan.segment_start(StringName(args["desde"])), 0.0)
	if args.has("hints-fast"):
		Hints.time_scale = 10.0


# ------------------------------------------------------------------ guion
func _intro() -> void:
	if _start_at > 0.0:
		return
	await Dialogue.say("TUERCA", "P2_VUELO_COMBUSTIBLE")
	await Dialogue.say("DUNA", "P2_VUELO_GASOLINERA")
	await Dialogue.say("DUNA", "P2_VUELO_PILOTAR")


func _start_flight() -> void:
	t = _start_at
	_segment = -1  # así el primer fotograma lanza el tramo en curso (frase, polvo...)
	_comets_done = FlightPlan.COMET_TIMES.filter(func(c: float) -> bool: return c < t).size()
	_next_spawn = t + 1.0
	flying = true
	Hints.provider = _hint
	Hints.reset()
	if _start_at <= 0.0:
		_show_controls()
	if _demo != "":
		print("DEMO paso: vuelo (%s)" % _demo)
	if _demo == "raton":
		_demo_mouse()


func _show_controls() -> void:
	controles.visible = true
	controles.modulate.a = 0.0
	create_tween().tween_property(controles, "modulate:a", 1.0, 0.4)
	var raton: Node2D = controles.get_node("Raton")
	var base := raton.position
	var tw := create_tween().set_loops(4)
	tw.tween_property(raton, "position", base + Vector2(60, 0), 0.6).set_trans(Tween.TRANS_SINE)
	tw.tween_property(raton, "position", base - Vector2(60, 0), 1.2).set_trans(Tween.TRANS_SINE)
	tw.tween_property(raton, "position", base, 0.6).set_trans(Tween.TRANS_SINE)
	# se esconde al pilotar un rato o, como mucho, a los 10 s
	var limit := _clock + 10.0
	while _steered < 1.0 and _clock < limit:
		await get_tree().process_frame
	await create_tween().tween_property(controles, "modulate:a", 0.0, 0.5).finished
	controles.visible = false
	tw.kill()


func _on_segment(seg: StringName) -> void:
	if _demo != "":
		print("DEMO paso: ", seg)
	if SEGMENT_LINES.has(seg):
		var l: Array = SEGMENT_LINES[seg]
		Dialogue.say(l[0], l[1], true)
	var storm := seg == &"tormenta"
	if storm:
		Audio.ambient("viento", -14.0)
	else:
		Audio.stop_ambient("viento", 2.0)
	var tw := create_tween().set_parallel(true)
	tw.tween_property(estrellas, "dust", 1.0 if storm else 0.0, 3.0)
	tw.tween_property(niebla, "color:a", 0.22 if storm else 0.0, 3.0)
	if seg == &"llegada":
		tw.tween_property(estrellas, "speed", 0.25, 6.0)


func _finish() -> void:
	_ending = true
	flying = false
	Hints.clear()
	_set_help(false)
	for l: Sprite2D in luces.values():
		l.visible = false
	await Dialogue.say("DUNA", "P2_VUELO_LLEGADA")
	Audio.sfx("happy", -4.0)
	var tw := create_tween().set_parallel(true)
	tw.tween_property(estacion, "scale", Vector2(2.4, 2.4), 3.0).set_trans(Tween.TRANS_QUAD).set_ease(Tween.EASE_IN)
	tw.tween_property(estacion, "position", WINDOW_CENTER + Vector2(0, 120), 3.0)
	tw.tween_property(estrellas, "speed", 0.05, 3.0)
	await tw.finished
	Audio.stop_ambient("motor", 1.0)
	GameState.set_flag("p2_vuelo_completo")
	if _demo != "":
		print("DEMO_OK golpes=%d" % hits)
	var next := NEXT if ResourceLoader.exists(NEXT) else FIN_DEMO
	GameState.scenario = next if next == NEXT else scene_file_path
	GameState.save_game()
	Scenes.change_to(next)


# ------------------------------------------------------------------ bucle
func _process(delta: float) -> void:
	_clock += delta
	_steer(delta)
	if flying:
		t += delta
		var seg := FlightPlan.segment_index(t)
		if seg != _segment:
			_segment = seg
			_on_segment(FlightPlan.SEGMENTS[seg][1])
		_spawn_due()
		_comets_due()
		if not _reserve and FlightPlan.fuel_at(t) < FlightPlan.RESERVE:
			_reserve = true
			luz_reserva.visible = true
			Audio.sfx("beep2", -6.0)
			Dialogue.say("TUERCA", "P2_VUELO_RESERVA", true)
		if t >= FlightPlan.DURATION and not _ending:
			_finish()
	_move_hazards(delta)
	_update_warning()
	_update_world(delta)
	_update_panel()


func _steer(delta: float) -> void:
	var before := ship
	var keys := Input.get_vector("ui_left", "ui_right", "ui_up", "ui_down")
	if _ending:
		keys = Vector2.ZERO
		_mouse_mode = false
	if _demo != "" and flying:
		keys = _autopilot()
	if keys != Vector2.ZERO:
		_mouse_mode = false
		ship = FlightPlan.steer(ship, ship + keys * 2.0, delta)
	elif _mouse_mode:
		ship = FlightPlan.steer(ship, _mouse_target, delta)
	var v := (ship - before) / maxf(delta, 0.0001)
	_vel = _vel.lerp(v / FlightPlan.SHIP_SPEED, clampf(delta * 10.0, 0.0, 1.0))
	if ship.distance_to(before) > 0.0005:
		_steered += delta
		Hints.reset()


func _unhandled_input(event: InputEvent) -> void:
	if event is InputEventMouseMotion or (event is InputEventMouseButton and event.pressed):
		var p: Vector2 = event.position
		var toy := _toy_at(p)
		Input.set_custom_mouse_cursor(CURSOR_ACTIVE if toy else CURSOR, Input.CURSOR_ARROW, Vector2(6, 4))
		if p.y < DASH_Y and not _ending:
			_mouse_mode = true
			_mouse_target = FlightPlan.clamp_ship((p - WINDOW_CENTER) / WINDOW_HALF)
		if event is InputEventMouseButton and event.button_index == MOUSE_BUTTON_LEFT and toy:
			_play_toy(toy)
			get_viewport().set_input_as_handled()


# ------------------------------------------------------------------ peligros
func _spawn_due() -> void:
	var interval := FlightPlan.interval_at(t)
	if interval <= 0.0:
		_next_spawn = t + 1.0
		return
	if t < _next_spawn:
		return
	_next_spawn = t + interval * _rng.randf_range(0.8, 1.2)
	var kinds := FlightPlan.kinds_for(FlightPlan.segment_at(t))
	_spawn(kinds[_rng.randi() % kinds.size()])


func _spawn(kind: int) -> void:
	var h := Hazard.new()
	h.kind = kind
	# casi siempre hacia donde está la nave (si no, no habría nada que esquivar), a veces al azar
	if _rng.randf() < 0.75:
		h.pos = ship + Vector2(_rng.randf_range(-0.3, 0.3), _rng.randf_range(-0.25, 0.25))
	else:
		h.pos = Vector2(_rng.randf_range(-1.0, 1.0), _rng.randf_range(-1.0, 1.0))
	h.pos = h.pos.clamp(Vector2(-1.1, -1.1), Vector2(1.1, 1.1))
	h.spin = _rng.randf_range(-1.2, 1.2) if kind != FlightPlan.Kind.METEOR else 0.0
	var s := Sprite2D.new()
	var options: Array = TEXTURES[kind]
	s.texture = options[_rng.randi() % options.size()]
	if kind == FlightPlan.Kind.METEOR:
		s.offset = Vector2(-130, 0) * IMPORT_SCALE[kind]  # la cabeza en el origen; la cola detrás
	s.rotation = _rng.randf_range(0, TAU)
	s.modulate.a = 0.0
	h.sprite = s
	peligros.add_child(s)
	_hazards.append(h)


func _move_hazards(delta: float) -> void:
	var gone: Array[Hazard] = []
	for h in _hazards:
		var z0 := h.z
		h.z -= delta / FlightPlan.travel_time(h.kind)
		if not h.passed and z0 > FlightPlan.HIT_Z and h.z <= FlightPlan.HIT_Z:
			h.passed = true
			if FlightPlan.hits(h.pos, h.kind, ship) and not _ending:
				_on_hit(h)
				gone.append(h)
				continue
			elif h.pos.distance_to(ship) < FlightPlan.radius(h.kind) + FlightPlan.SHIP_RADIUS + 0.4:
				Audio.sfx("whoosh", -10.0, 0.15)
		if h.z <= 0.03:
			gone.append(h)
			continue
		_place_hazard(h, delta)
	for h in gone:
		_hazards.erase(h)
		h.sprite.queue_free()
	# los más cercanos se dibujan encima
	_hazards.sort_custom(func(a: Hazard, b: Hazard) -> bool: return a.z > b.z)
	for i in _hazards.size():
		peligros.move_child(_hazards[i].sprite, i)


func _place_hazard(h: Hazard, delta: float) -> void:
	var s := h.sprite
	s.position = FlightPlan.project(h.pos, h.z, ship, Vector2.ZERO)
	var k: float = FlightPlan.screen_radius(h.kind, h.z) / (TEXTURE_RADIUS[h.kind] * IMPORT_SCALE[h.kind])
	s.scale = Vector2(k, k)
	if h.kind == FlightPlan.Kind.METEOR:
		s.rotation = s.position.angle() if s.position.length() > 1.0 else 0.0
	else:
		s.rotation += h.spin * delta
	var alpha := clampf((1.0 - h.z) / 0.15, 0.0, 1.0)
	# en la tormenta, los lejanos se esconden entre el polvo
	alpha *= lerpf(1.0, clampf((0.85 - h.z) / 0.3, 0.0, 1.0), estrellas.dust)
	s.modulate.a = alpha


func _on_hit(h: Hazard) -> void:
	hits += 1
	_shake = 0.45
	Audio.sfx("golpe", -2.0, 0.1)
	var at := h.sprite.position
	_puff(at)
	_set_help(true)
	Hints.reset()
	if _clock - _last_hit_line >= HIT_LINE_GAP and not Dialogue.active:
		_last_hit_line = _clock
		var l: Array = HIT_LINES[_hit_line % HIT_LINES.size()]
		_hit_line += 1
		Dialogue.say(l[0], l[1], true)


func _puff(at: Vector2) -> void:
	var p := Sprite2D.new()
	p.texture = POLVO
	p.position = at
	p.scale = Vector2(1.2, 1.2)
	mundo.add_child(p)
	var tw := p.create_tween().set_parallel(true)
	tw.tween_property(p, "scale", Vector2(4, 4), 0.7).set_ease(Tween.EASE_OUT)
	tw.tween_property(p, "modulate:a", 0.0, 0.7)
	tw.chain().tween_callback(p.queue_free)
	var sparks := CPUParticles2D.new()
	sparks.texture = CHISPA
	sparks.amount = 24
	sparks.one_shot = true
	sparks.explosiveness = 0.95
	sparks.lifetime = 0.7
	sparks.spread = 180.0
	sparks.gravity = Vector2.ZERO
	sparks.initial_velocity_min = 300.0
	sparks.initial_velocity_max = 700.0
	sparks.scale_amount_min = 0.6
	sparks.scale_amount_max = 1.2
	sparks.color = Color("ffe6a8")
	sparks.position = at
	mundo.add_child(sparks)
	sparks.emitting = true
	sparks.finished.connect(sparks.queue_free)


func _comets_due() -> void:
	if _comets_done >= FlightPlan.COMET_TIMES.size() or t < FlightPlan.COMET_TIMES[_comets_done]:
		return
	_comets_done += 1
	cometa.visible = true
	var y := _rng.randf_range(130, 260)
	cometa.position = Vector2(-200, y)
	cometa.rotation = 0.12
	var tw := create_tween()
	tw.tween_property(cometa, "position", Vector2(2150, y + 260), 7.0)
	tw.tween_callback(func() -> void: cometa.visible = false)
	if _comets_done == 1:
		Audio.sfx("sparkle", -8.0)
		Dialogue.say("DUNA", "P2_VUELO_COMETA", true)


# ------------------------------------------------------------------ ayudas
## Peligro que chocaría si la nave no se mueve (el más cercano), o null.
func _threat() -> Hazard:
	var best: Hazard = null
	for h in _hazards:
		if h.passed or h.z > 0.75 or not FlightPlan.hits(h.pos, h.kind, ship):
			continue
		if best == null or h.z < best.z:
			best = h
	return best


## Las luces del radar se encienden del lado por el que viene el peligro (con un pitido);
## con la ayuda activa, además una flecha grande dice hacia dónde apartarse.
func _update_warning() -> void:
	var h := _threat() if flying else null
	var side := Vector2.ZERO
	if h:
		var d := h.pos - ship
		if d.length() < 0.05:
			side = Vector2.UP
		elif absf(d.x) >= absf(d.y):
			side = Vector2.RIGHT if d.x > 0.0 else Vector2.LEFT
		else:
			side = Vector2.DOWN if d.y > 0.0 else Vector2.UP
		if not h.warned:
			h.warned = true
			Audio.sfx("beep1", -14.0)
	var blink := 0.65 + 0.35 * sin(_clock * 14.0)
	for dir: Vector2 in luces:
		var l: Sprite2D = luces[dir]
		l.visible = dir == side
		l.modulate.a = blink
	var help := h != null and _clock < _help_until
	flecha.visible = help
	if help:
		var dir := FlightPlan.dodge_direction(h.pos, ship)
		flecha.rotation = dir.angle()
		flecha.position = WINDOW_CENTER + dir * (170.0 + 20.0 * sin(_clock * 8.0))


func _set_help(on: bool) -> void:
	_help_until = _clock + HELP_TIME if on else -1.0


## Pistas por inactividad (Hints): si no se pilota en un rato, se enciende la ayuda.
func _hint(level: int) -> void:
	if not flying:
		return
	_set_help(true)
	if level >= 2:
		for l: Sprite2D in luces.values():
			l.scale = Vector2(0.9, 0.9)
			create_tween().tween_property(l, "scale", Vector2(0.6, 0.6), 0.6)


# ------------------------------------------------------------------ dibujo
func _update_world(delta: float) -> void:
	var shake := Vector2.ZERO
	if _shake > 0.0:
		_shake -= delta
		var a := 18.0 * _shake / 0.45
		shake = Vector2(_rng.randf_range(-a, a), _rng.randf_range(-a, a))
	mundo.position = WINDOW_CENTER + shake
	mundo.rotation = -_vel.x * 0.06
	cabina.position = shake * 0.5
	estrellas.ship = ship
	# el fondo lejano apenas se mueve
	var far := -ship * Vector2(40, 30)
	%Fondo.position = Vector2(960, 540) + far
	var p := FlightPlan.progress_at(t) if t >= 0.0 else 0.0
	planeta.position = Vector2(lerpf(1550, 250, p), 470) + far * 1.5
	if not _ending:
		var k := lerpf(0.06, 0.6, p * p * p)
		estacion.scale = Vector2(k, k)
		estacion.position = WINDOW_CENTER + Vector2(0, -20) + far * (1.0 + 3.0 * p)


func _update_panel() -> void:
	var tt := maxf(t, 0.0)
	var fuel := FlightPlan.fuel_at(tt)
	aguja.rotation = deg_to_rad(150.0 + 240.0 * fuel + 90.0) + 0.02 * sin(_clock * 9.0)
	if _reserve:
		luz_reserva.modulate.a = 0.5 + 0.5 * sin(_clock * 6.0)
	navecita.position.x = lerpf(ROUTE_X.x, ROUTE_X.y, FlightPlan.progress_at(tt))
	mando.rotation = _vel.x * 0.35
	mando.scale.y = 1.0 + _vel.y * 0.12
	# el muñeco se balancea con los giros
	var muneco: Sprite2D = %Muneco
	if not _toy_busy.has(muneco):
		muneco.rotation = lerpf(muneco.rotation, -_vel.x * 0.3 + 0.04 * sin(_clock * 3.0), 0.1)
	var blub: Sprite2D = %Blub
	if not _toy_busy.has(blub):
		blub.position.y = 925.0 + 5.0 * sin(_clock * 2.0)


# ------------------------------------------------------------------ juguetes
func _toy_at(p: Vector2) -> Sprite2D:
	for toy in juguetes:
		var r := toy.get_rect().grow(16.0)
		if r.has_point(toy.to_local(p)):
			return toy
	return null


func _play_toy(toy: Sprite2D) -> void:
	if _toy_busy.has(toy):
		return
	_toy_busy[toy] = true
	toy.set_meta(&"tocado", true)
	var tw := create_tween()
	match toy.name:
		"BotonRojo", "BotonVerde", "BotonAmarillo":
			var n: int = ["BotonRojo", "BotonVerde", "BotonAmarillo"].find(toy.name) + 3
			Audio.sfx("beep%d" % n, -4.0)
			tw.tween_property(toy, "scale", Vector2(0.88, 0.8), 0.06)
			tw.parallel().tween_property(toy, "modulate", Color(1.6, 1.6, 1.4), 0.06)
			tw.tween_property(toy, "scale", Vector2.ONE, 0.15)
			tw.parallel().tween_property(toy, "modulate", Color.WHITE, 0.3)
		"Palanca":
			Audio.sfx("palanca", -4.0)
			var to := 0.0 if toy.rotation > 0.2 else 0.45
			tw.tween_property(toy, "rotation", to, 0.18).set_trans(Tween.TRANS_BACK).set_ease(Tween.EASE_OUT)
		"Claxon":
			Audio.sfx("claxon", -2.0)
			var base := toy.scale
			for i in 2:
				tw.tween_property(toy, "scale", base * Vector2(0.9, 1.12), 0.09)
				tw.tween_property(toy, "scale", base, 0.16)
		"Muneco":
			Audio.sfx("boing", -4.0)
			tw.tween_property(toy, "scale", Vector2(1.1, 0.7), 0.08)
			tw.tween_property(toy, "scale", Vector2(0.92, 1.25), 0.14)
			tw.tween_property(toy, "scale", Vector2.ONE, 0.5).set_trans(Tween.TRANS_ELASTIC).set_ease(Tween.EASE_OUT)
			tw.parallel().tween_property(toy, "rotation", 0.0, 0.5)
		"Blub":
			Audio.sfx("bubble", -2.0)
			var y := toy.position.y
			tw.tween_property(toy, "position:y", y - 28.0, 0.2).set_trans(Tween.TRANS_QUAD).set_ease(Tween.EASE_OUT)
			tw.parallel().tween_property(toy, "rotation", 0.3, 0.2)
			tw.tween_property(toy, "position:y", y, 0.35).set_trans(Tween.TRANS_BOUNCE).set_ease(Tween.EASE_OUT)
			tw.parallel().tween_property(toy, "rotation", 0.0, 0.35)
	await tw.finished
	_toy_busy.erase(toy)


# ------------------------------------------------------------------ demo
## Piloto automático de las pruebas: se aparta del peligro que viene (o se queda quieto).
func _autopilot() -> Vector2:
	if _demo == "quieto" or _demo == "raton":
		return Vector2.ZERO
	var h := _threat()
	if h == null:
		return -ship.limit_length(1.0) if ship.length() > 0.3 else Vector2.ZERO
	return FlightPlan.dodge_direction(h.pos, ship)


## Prueba del ratón con eventos de verdad: pilota hacia dos puntos del cristal y toca los juguetes.
func _demo_mouse() -> void:
	for target: Vector2 in [Vector2(1560, 200), Vector2(400, 600)]:
		var ev := InputEventMouseMotion.new()
		ev.position = get_viewport().get_screen_transform() * target  # a coordenadas de la ventana
		Input.parse_input_event(ev)
		await get_tree().create_timer(1.5, false).timeout
		var want := FlightPlan.clamp_ship((target - WINDOW_CENTER) / WINDOW_HALF)
		print("DEMO raton: puntero %s -> nave %s (objetivo %s) %s" % [target, ship.snapped(Vector2(0.01, 0.01)),
				want.snapped(Vector2(0.01, 0.01)), "OK" if ship.distance_to(want) < 0.05 else "FALLO"])
	for toy in juguetes:
		var click := InputEventMouseButton.new()
		click.button_index = MOUSE_BUTTON_LEFT
		click.pressed = true
		var at := toy.global_position + (toy.get_rect().get_center() * toy.scale).rotated(toy.rotation)
		click.position = get_viewport().get_screen_transform() * at
		Input.parse_input_event(click)
		var up := click.duplicate() as InputEventMouseButton
		up.pressed = false
		Input.parse_input_event(up)
		await get_tree().create_timer(0.3, false).timeout
		print("DEMO juguete: %s %s" % [toy.name, "OK" if _toy_busy.has(toy) or toy.get_meta(&"tocado", false) else "FALLO"])
