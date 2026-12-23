class_name Hotspot
extends Area2D
## Zona interactiva de un escenario. Su forma es el CollisionShape2D o CollisionPolygon2D
## hijo (se edita en el editor). El escenario decide qué pasa en Scenario.interact().

## Nodo que se ilumina al pasar el ratón por encima.
@export var highlight: NodePath
## Marker2D donde se coloca la protagonista antes de interactuar. Vacío: no camina.
@export var stand: NodePath
## Hacia dónde mira la protagonista al llegar.
@export_enum("Izquierda:-1", "Derecha:1") var facing: int = 1
## Si dos zonas se solapan, gana la de mayor prioridad.
@export var pick_priority := 0
## Se ejecuta al momento, sin caminar ni bloquear (juguetes como la lámpara).
@export var instant := false
@export var enabled := true

const HOVER := Color(1.22, 1.18, 1.06)

var _pulse: Tween


func _ready() -> void:
	monitoring = false
	monitorable = false
	input_pickable = false
	add_to_group(&"hotspots")


func contains(p: Vector2) -> bool:
	if not enabled or not is_visible_in_tree():
		return false
	for c in get_children():
		if c is CollisionShape2D and c.shape:
			var local: Vector2 = c.global_transform.affine_inverse() * p
			var sh: Shape2D = c.shape
			if sh is RectangleShape2D and Rect2(-sh.size / 2.0, sh.size).has_point(local):
				return true
			if sh is CircleShape2D and local.length() <= sh.radius:
				return true
		elif c is CollisionPolygon2D:
			var local2: Vector2 = c.global_transform.affine_inverse() * p
			if Geometry2D.is_point_in_polygon(local2, c.polygon):
				return true
	return false


func target() -> CanvasItem:
	return get_node_or_null(highlight) as CanvasItem


func stand_point() -> Variant:
	var n := get_node_or_null(stand) as Node2D
	return n.global_position if n else null


func set_hovered(on: bool) -> void:
	var t := target()
	if t and not (_pulse and _pulse.is_running()):
		create_tween().tween_property(t, "modulate", HOVER if on else Color.WHITE, 0.15)


## Brillo suave intermitente para las pistas de nivel 1.
func pulse(times := 3) -> void:
	var t := target()
	if t == null:
		return
	if _pulse:
		_pulse.kill()
	_pulse = create_tween()
	for i in times:
		_pulse.tween_property(t, "modulate", Color(1.45, 1.4, 1.15), 0.45).set_trans(Tween.TRANS_SINE)
		_pulse.tween_property(t, "modulate", Color.WHITE, 0.45).set_trans(Tween.TRANS_SINE)
	await _pulse.finished
