class_name Robot
extends Node2D
## Robot protagonista. Está montado con piezas recortadas (piernas, cuerpo, cabeza,
## brazos) y se anima por código: caminar, respirar, parpadear, alcanzar cosas...
## El origen del nodo está en los pies, para ordenar por profundidad (y-sort).

const ART := "res://assets/art/"
const SPEED := 330.0
const HIP_Y := -137.0
const TORSO_Y := -130.0
const LOOK := Vector2(5, 1)

var sfx: Sfx
var facing := 1
var walking := false

var _rig: Node2D
var _torso: Node2D
var _head: Node2D
var _eyes: Node2D
var _pupils: Sprite2D
var _arm_f: Sprite2D
var _arm_b: Sprite2D
var _leg_f: Sprite2D
var _leg_b: Sprite2D
var _chest: Sprite2D
var _tool: Sprite2D
var _move_tween: Tween
var _phase := 0.0
var _t := 0.0
var _blink_in := 2.0
var _arms_busy := false
var _head_busy := false
var _look := LOOK
var _last_step := 1.0


func _ready() -> void:
	_rig = Node2D.new()
	add_child(_rig)
	_leg_b = _part("robot_leg", Vector2(35, 8), Vector2(-20, HIP_Y), _rig)
	_leg_b.modulate = Color(0.7, 0.68, 0.66)
	_leg_f = _part("robot_leg", Vector2(35, 8), Vector2(16, HIP_Y), _rig)

	_torso = Node2D.new()
	_torso.position = Vector2(0, TORSO_Y)
	_rig.add_child(_torso)
	_arm_b = _part("robot_arm", Vector2(25, 10), Vector2(-64, -112), _torso)
	_arm_b.modulate = Color(0.72, 0.7, 0.68)
	_part("robot_body", Vector2(85, 152), Vector2.ZERO, _torso)

	_chest = Sprite2D.new()
	_chest.texture = load(ART + "soft.svg")
	_chest.position = Vector2(0, -72)
	_chest.scale = Vector2(0.55, 0.55)
	_chest.modulate = Color(0.45, 1.0, 0.9, 0.8)
	var add := CanvasItemMaterial.new()
	add.blend_mode = CanvasItemMaterial.BLEND_MODE_ADD
	_chest.material = add
	_torso.add_child(_chest)

	_head = Node2D.new()
	_head.position = Vector2(0, -132)
	_torso.add_child(_head)
	_part("robot_head", Vector2(110, 272), Vector2.ZERO, _head)
	_eyes = Node2D.new()
	_eyes.position = Vector2(0, -92)
	_head.add_child(_eyes)
	var whites := Sprite2D.new()
	whites.texture = load(ART + "robot_eyes.svg")
	_eyes.add_child(whites)
	_pupils = Sprite2D.new()
	_pupils.texture = load(ART + "robot_pupils.svg")
	_pupils.position = LOOK
	_eyes.add_child(_pupils)
	_part("robot_helmet", Vector2(110, 272), Vector2.ZERO, _head)

	_arm_f = _part("robot_arm", Vector2(25, 10), Vector2(64, -112), _torso)
	_tool = Sprite2D.new()
	_tool.texture = load(ART + "wrench.svg")
	_tool.rotation = -PI / 2
	_tool.scale = Vector2(0.8, 0.8)
	_tool.position = Vector2(0, 146)
	_tool.visible = false
	_arm_f.add_child(_tool)


func _part(tex: String, pivot: Vector2, pos: Vector2, parent: Node) -> Sprite2D:
	var s := Sprite2D.new()
	s.texture = load(ART + tex + ".svg")
	s.centered = false
	s.offset = -pivot
	s.position = pos
	parent.add_child(s)
	return s


func _process(delta: float) -> void:
	_t += delta
	scale = Vector2.ONE * lerpf(0.56, 0.68, clampf((position.y - 880.0) / 130.0, 0.0, 1.0))
	var k := 1.0 - exp(-delta * 12.0)
	if walking:
		_phase += delta * 10.0
		var sw := sin(_phase)
		_leg_f.rotation = sw * 0.38
		_leg_b.rotation = -sw * 0.38
		_torso.position.y = TORSO_Y - absf(cos(_phase)) * 7.0
		if not _arms_busy:
			_arm_f.rotation = -sw * 0.45
			_arm_b.rotation = sw * 0.45
		if not _head_busy:
			_head.rotation = sin(_phase * 2.0) * 0.03
		if signf(sw) != _last_step:
			_last_step = signf(sw)
			if sfx:
				sfx.play("step", -12.0, 0.15)
	else:
		_leg_f.rotation = lerpf(_leg_f.rotation, 0.0, k)
		_leg_b.rotation = lerpf(_leg_b.rotation, 0.0, k)
		_torso.position.y = lerpf(_torso.position.y, TORSO_Y + sin(_t * 2.2) * 2.0, k)
		if not _arms_busy:
			_arm_f.rotation = lerpf(_arm_f.rotation, sin(_t * 1.6) * 0.05, k)
			_arm_b.rotation = lerpf(_arm_b.rotation, -sin(_t * 1.6) * 0.05, k)
		if not _head_busy:
			_head.rotation = lerpf(_head.rotation, sin(_t * 1.1) * 0.04, k)
	_pupils.position = _pupils.position.lerp(_look, k)
	_chest.modulate.a = 0.55 + 0.3 * sin(_t * 3.0)
	_blink_in -= delta
	if _blink_in <= 0.0:
		_blink_in = randf_range(2.0, 5.0)
		blink()


func set_facing(dir: int) -> void:
	if dir == 0:
		return
	facing = dir
	_rig.scale.x = float(dir)


func walk_to(target: Vector2) -> void:
	if _move_tween:
		_move_tween.kill()
	var dist := position.distance_to(target)
	if dist < 3.0:
		walking = false
		return
	if absf(target.x - position.x) > 4.0:
		set_facing(1 if target.x > position.x else -1)
	walking = true
	_move_tween = create_tween()
	_move_tween.tween_property(self, "position", target, dist / SPEED)
	await _move_tween.finished
	walking = false


func blink() -> void:
	var tw := create_tween()
	tw.tween_property(_eyes, "scale:y", 0.1, 0.06)
	tw.tween_property(_eyes, "scale:y", 1.0, 0.09)


## Levanta el brazo delantero hasta `angle` (radianes; -PI/2 es al frente, -PI arriba).
func reach(angle: float, hold := 0.2) -> void:
	_arms_busy = true
	var tw := create_tween()
	tw.tween_property(_arm_f, "rotation", angle, 0.28).set_trans(Tween.TRANS_BACK).set_ease(Tween.EASE_OUT)
	await tw.finished
	await get_tree().create_timer(hold).timeout


func lower_arm() -> void:
	var tw := create_tween().set_parallel(true)
	tw.tween_property(_arm_f, "rotation", 0.0, 0.3).set_trans(Tween.TRANS_SINE)
	tw.tween_property(_arm_b, "rotation", 0.0, 0.3).set_trans(Tween.TRANS_SINE)
	await tw.finished
	_arms_busy = false


func swing_tool() -> void:
	_arms_busy = true
	var tw := create_tween()
	tw.tween_property(_arm_f, "rotation", -2.6, 0.16).set_trans(Tween.TRANS_SINE)
	tw.tween_property(_arm_f, "rotation", -1.75, 0.1).set_trans(Tween.TRANS_QUAD).set_ease(Tween.EASE_IN)
	await tw.finished


func hold_tool(v: bool) -> void:
	_tool.visible = v


func shake_head() -> void:
	_head_busy = true
	var tw := create_tween()
	for a in [0.22, -0.22, 0.18, -0.14, 0.0]:
		tw.tween_property(_head, "rotation", a, 0.11).set_trans(Tween.TRANS_SINE)
	await tw.finished
	_head_busy = false


func look_up(on: bool) -> void:
	_head_busy = on
	_look = Vector2(3, -8) if on else LOOK
	create_tween().tween_property(_head, "rotation", -0.14 if on else 0.0, 0.3).set_trans(Tween.TRANS_SINE)


func hop(height := 40.0) -> void:
	var tw := create_tween()
	tw.tween_property(_rig, "scale:y", 0.88, 0.08)
	tw.tween_property(_rig, "position:y", -height, 0.18).set_trans(Tween.TRANS_QUAD).set_ease(Tween.EASE_OUT)
	tw.parallel().tween_property(_rig, "scale:y", 1.06, 0.12)
	tw.tween_property(_rig, "position:y", 0.0, 0.16).set_trans(Tween.TRANS_QUAD).set_ease(Tween.EASE_IN)
	tw.parallel().tween_property(_rig, "scale:y", 1.0, 0.16)
	await tw.finished


func celebrate() -> void:
	_arms_busy = true
	var tw := create_tween().set_parallel(true)
	tw.tween_property(_arm_f, "rotation", -2.7, 0.2).set_trans(Tween.TRANS_BACK)
	tw.tween_property(_arm_b, "rotation", 2.7, 0.2).set_trans(Tween.TRANS_BACK)
	await tw.finished
	await hop(55.0)
	await hop(40.0)
	await lower_arm()
