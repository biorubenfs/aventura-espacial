class_name Character
extends Node2D
## Personaje por piezas recortadas, animado por código. El origen está en los pies.
##
## Nodos que espera la escena (con nombre único, %): Rig, Torso, Head, Eyes, Pupils,
## LegFront, LegBack, ArmFront, ArmBack. Opcionales: Mouth (bocas), Hand (objeto en la
## mano), Curls (sus hijos se balancean al andar), Chest (luz que parpadea al hablar, para
## personajes sin boca como Tuerca).
## Mira a la derecha por defecto; set_facing(-1) lo voltea.

## Identificador de quien habla en Dialogue (mueve la boca cuando dice algo).
@export var speaker_id := "DUNA"
@export var speed := 300.0
## Escala del personaje cerca del fondo (y=880) y cerca de la cámara (y=1010).
@export var depth_scale := Vector2(0.6, 0.7)
## Bocas: [cerrada, abierta, o].
@export var mouth_textures: Array[Texture2D] = []

const LOOK := Vector2(4, 1)
const REACH := {"alto": -2.6, "medio": -1.7, "bajo": -0.9}

var facing := 1
var walking := false

@onready var rig: Node2D = %Rig
@onready var torso: Node2D = %Torso
@onready var head: Node2D = %Head
@onready var eyes: Node2D = %Eyes
@onready var pupils: Node2D = %Pupils
@onready var leg_front: Node2D = %LegFront
@onready var leg_back: Node2D = %LegBack
@onready var arm_front: Node2D = %ArmFront
@onready var arm_back: Node2D = %ArmBack
@onready var mouth: Sprite2D = get_node_or_null("%Mouth")
@onready var hand: Sprite2D = get_node_or_null("%Hand")
@onready var curls: Node2D = get_node_or_null("%Curls")
@onready var chest: CanvasItem = get_node_or_null("%Chest")

var _torso_y := 0.0
var _move_tween: Tween
var _phase := 0.0
var _t := 0.0
var _blink_in := 2.0
var _arms_busy := false
var _head_busy := false
var _dancing := false
var _look := LOOK
var _last_step := 1.0
var _talking := false
var _mouth_in := 0.0
var _bubble: Node2D
var _sitting := false
var _chest_alpha := 1.0


func _ready() -> void:
	_torso_y = torso.position.y
	if chest:
		_chest_alpha = chest.modulate.a
	Dialogue.talking_changed.connect(_on_talking_changed)
	Dialogue.line_finished.connect(func(sp: String, _k: String): if sp == speaker_id: _set_talking_off())
	_update_scale()


func _process(delta: float) -> void:
	_t += delta
	_update_scale()
	var k := 1.0 - exp(-delta * 12.0)
	if walking:
		_phase += delta * 10.0
		var sw := sin(_phase)
		leg_front.rotation = sw * 0.4
		leg_back.rotation = -sw * 0.4
		torso.position.y = _torso_y - absf(cos(_phase)) * 6.0
		if not _arms_busy:
			arm_front.rotation = -sw * 0.45
			arm_back.rotation = sw * 0.45
		if not _head_busy:
			head.rotation = sin(_phase * 2.0) * 0.03
		if signf(sw) != _last_step:
			_last_step = signf(sw)
			Audio.sfx("step", -12.0, 0.15)
	else:
		var leg := -1.5 if _sitting else 0.0
		leg_front.rotation = lerpf(leg_front.rotation, leg, k)
		leg_back.rotation = lerpf(leg_back.rotation, leg, k)
		if not _dancing:
			torso.position.y = lerpf(torso.position.y, _torso_y + sin(_t * 2.2) * 1.8, k)
		if not _arms_busy:
			arm_front.rotation = lerpf(arm_front.rotation, sin(_t * 1.6) * 0.05, k)
			arm_back.rotation = lerpf(arm_back.rotation, -sin(_t * 1.6) * 0.05, k)
		if not _head_busy:
			head.rotation = lerpf(head.rotation, sin(_t * 1.1) * 0.04, k)
	if curls:
		var amp := 0.16 if walking or _dancing else 0.05
		for i in curls.get_child_count():
			var c := curls.get_child(i) as Node2D
			c.rotation = sin(_t * (9.0 if walking else 2.0) + i * 1.7) * amp
	pupils.position = pupils.position.lerp(_look, k)
	_update_mouth(delta)
	_blink_in -= delta
	if _blink_in <= 0.0:
		_blink_in = randf_range(2.0, 5.0)
		blink()


func _update_scale() -> void:
	var s := lerpf(depth_scale.x, depth_scale.y, clampf((position.y - 880.0) / 130.0, 0.0, 1.0))
	scale = Vector2(s, s)


func _update_mouth(delta: float) -> void:
	if chest:
		var a := _chest_alpha * (0.45 + 0.55 * absf(sin(_t * 14.0))) if _talking else _chest_alpha
		chest.modulate.a = lerpf(chest.modulate.a, a, 0.5)
	if mouth == null and _talking and not _head_busy:
		head.rotation = sin(_t * 9.0) * 0.05
	if mouth == null or mouth_textures.size() < 3:
		return
	if _talking:
		_mouth_in -= delta
		if _mouth_in <= 0.0:
			_mouth_in = randf_range(0.08, 0.15)
			mouth.texture = mouth_textures[[1, 2, 1, 0][randi() % 4]]


func _on_talking_changed(sp: String, on: bool) -> void:
	if sp != speaker_id:
		return
	if on:
		_talking = true
	else:
		_set_talking_off()


func _set_talking_off() -> void:
	_talking = false
	if mouth and mouth_textures.size() > 0:
		mouth.texture = mouth_textures[0]


# ------------------------------------------------------------------ movimiento
func set_facing(dir: int) -> void:
	if dir == 0:
		return
	facing = dir
	rig.scale.x = float(dir)


func face_towards(x: float) -> void:
	if absf(x - position.x) > 4.0:
		set_facing(1 if x > position.x else -1)


func walk_to(target: Vector2) -> void:
	if _move_tween:
		_move_tween.kill()
	var dist := position.distance_to(target)
	if dist < 3.0:
		walking = false
		return
	face_towards(target.x)
	walking = true
	_move_tween = create_tween()
	_move_tween.tween_property(self, "position", target, dist / speed)
	await _move_tween.finished
	walking = false


## Sentado en el suelo (piernas hacia delante).
func sit(on: bool, animate := true) -> void:
	_sitting = on
	var y := 118.0 if on else 0.0
	if animate:
		create_tween().tween_property(rig, "position:y", y, 0.4).set_trans(Tween.TRANS_QUAD)
	else:
		rig.position.y = y
		leg_front.rotation = -1.5 if on else 0.0
		leg_back.rotation = leg_front.rotation


func stop() -> void:
	if _move_tween:
		_move_tween.kill()
	walking = false


# --------------------------------------------------------------- expresiones
func blink() -> void:
	var tw := create_tween()
	tw.tween_property(eyes, "scale:y", 0.1, 0.06)
	tw.tween_property(eyes, "scale:y", 1.0, 0.09)


func look_up(on: bool) -> void:
	_head_busy = on
	_look = Vector2(3, -7) if on else LOOK
	create_tween().tween_property(head, "rotation", -0.14 if on else 0.0, 0.3).set_trans(Tween.TRANS_SINE)


## Alcanza algo a la altura "alto", "medio" o "bajo".
func reach(height := "medio", hold := 0.2) -> void:
	_arms_busy = true
	var tw := create_tween()
	tw.tween_property(arm_front, "rotation", REACH.get(height, -1.7), 0.28) \
			.set_trans(Tween.TRANS_BACK).set_ease(Tween.EASE_OUT)
	await tw.finished
	await get_tree().create_timer(hold, false).timeout


func lower_arms() -> void:
	var tw := create_tween().set_parallel(true)
	tw.tween_property(arm_front, "rotation", 0.0, 0.3).set_trans(Tween.TRANS_SINE)
	tw.tween_property(arm_back, "rotation", 0.0, 0.3).set_trans(Tween.TRANS_SINE)
	await tw.finished
	_arms_busy = false


## Frota algo con la mano (limpiar, pulir).
func rub(times := 3) -> void:
	_arms_busy = true
	var tw := create_tween()
	for i in times:
		tw.tween_property(arm_front, "rotation", -1.35, 0.12).set_trans(Tween.TRANS_SINE)
		tw.tween_property(arm_front, "rotation", -1.95, 0.12).set_trans(Tween.TRANS_SINE)
	await tw.finished


## Señala hacia una x del mundo.
func point(x: float, seconds := 0.9) -> void:
	face_towards(x)
	await reach("medio", seconds)
	await lower_arms()


## Mira hacia una x del mundo sin girarse (pupilas).
func glance(x: float) -> void:
	_look = Vector2(clampf((x - global_position.x) * float(facing) * 0.02, -6.0, 6.0), 1.0)


func shake_head() -> void:
	_head_busy = true
	var tw := create_tween()
	for a in [0.2, -0.2, 0.16, -0.12, 0.0]:
		tw.tween_property(head, "rotation", a, 0.11).set_trans(Tween.TRANS_SINE)
	await tw.finished
	_head_busy = false


func hop(height := 40.0) -> void:
	var tw := create_tween()
	tw.tween_property(rig, "scale:y", 0.9, 0.08)
	tw.tween_property(rig, "position:y", -height, 0.18).set_trans(Tween.TRANS_QUAD).set_ease(Tween.EASE_OUT)
	tw.parallel().tween_property(rig, "scale:y", 1.05, 0.12)
	tw.tween_property(rig, "position:y", 0.0, 0.16).set_trans(Tween.TRANS_QUAD).set_ease(Tween.EASE_IN)
	tw.parallel().tween_property(rig, "scale:y", 1.0, 0.16)
	await tw.finished


func celebrate() -> void:
	_arms_busy = true
	var tw := create_tween().set_parallel(true)
	tw.tween_property(arm_front, "rotation", -2.7, 0.2).set_trans(Tween.TRANS_BACK)
	tw.tween_property(arm_back, "rotation", 2.7, 0.2).set_trans(Tween.TRANS_BACK)
	await tw.finished
	await hop(50.0)
	await hop(35.0)
	await lower_arms()


## Estirarse al despertar.
func stretch() -> void:
	_arms_busy = true
	var tw := create_tween().set_parallel(true)
	tw.tween_property(arm_front, "rotation", -2.9, 0.5).set_trans(Tween.TRANS_SINE)
	tw.tween_property(arm_back, "rotation", 2.9, 0.5).set_trans(Tween.TRANS_SINE)
	tw.tween_property(rig, "scale:y", 1.06, 0.5).set_trans(Tween.TRANS_SINE)
	await tw.finished
	await get_tree().create_timer(0.4, false).timeout
	create_tween().tween_property(rig, "scale:y", 1.0, 0.3)
	await lower_arms()


func dance(seconds := 4.0) -> void:
	_dancing = true
	_arms_busy = true
	var end := _t + seconds
	var side := 1.0
	while _t < end and is_inside_tree():
		var tw := create_tween().set_parallel(true)
		tw.tween_property(arm_front, "rotation", -2.3 * (0.6 + 0.4 * side), 0.25)
		tw.tween_property(arm_back, "rotation", 2.3 * (0.6 + 0.4 * -side), 0.25)
		tw.tween_property(rig, "rotation", 0.08 * side, 0.25).set_trans(Tween.TRANS_SINE)
		tw.tween_property(torso, "position:y", _torso_y - 8.0, 0.25)
		await tw.finished
		side = -side
	create_tween().tween_property(rig, "rotation", 0.0, 0.2)
	_dancing = false
	await lower_arms()


## Bocadillo de pensamiento con un dibujo (pistas sin texto).
func think(icon: Texture2D, seconds := 1.8) -> void:
	if _bubble == null:
		_bubble = Node2D.new()
		var b := Sprite2D.new()
		b.texture = load("res://assets/art/comun/bocadillo.svg")
		_bubble.add_child(b)
		var i := Sprite2D.new()
		i.name = "Icon"
		i.position = Vector2(0, -22)
		_bubble.add_child(i)
		add_child(_bubble)
	var ic := _bubble.get_node("Icon") as Sprite2D
	ic.texture = icon
	if icon:
		var sz := icon.get_size()
		ic.scale = Vector2.ONE * minf(150.0 / maxf(sz.x, 1.0), 110.0 / maxf(sz.y, 1.0))
	_bubble.position = Vector2(150, -640)
	var target := Vector2.ONE / scale.x
	_bubble.scale = Vector2.ZERO
	_bubble.visible = true
	var tw := create_tween()
	tw.tween_property(_bubble, "scale", target, 0.3).set_trans(Tween.TRANS_BACK).set_ease(Tween.EASE_OUT)
	await get_tree().create_timer(seconds, false).timeout
	tw = create_tween()
	tw.tween_property(_bubble, "scale", Vector2.ZERO, 0.2).set_trans(Tween.TRANS_BACK).set_ease(Tween.EASE_IN)
	await tw.finished
	_bubble.visible = false


## Objeto en la mano (null para soltarlo).
func hold(tex: Texture2D) -> void:
	if hand:
		hand.texture = tex
		hand.visible = tex != null
