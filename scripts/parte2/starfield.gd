class_name StarField
extends Node2D
## Estrellas que vienen hacia la pantalla (falso 3D) y, en la tormenta, motas de polvo.
## Se dibuja con _draw (sin sprites ni partículas): barato en la gráfica integrada.
## Su origen es el centro de la ventana de la cabina.

const STARS := 140
const DUST := 70
const SPREAD := 3.2
const STAR_COLORS := [Color("f4e8c8"), Color("d8efe8"), Color("f7d9a8"), Color("ffffff")]
const DUST_COLORS := [Color("f3dcb4"), Color("d9a97a"), Color("c98fa0")]

## Velocidad de avance (unidades de profundidad por segundo).
var speed := 0.45
## 0 sin polvo, 1 tormenta de polvo en pleno.
var dust := 0.0
## Posición de la nave (ver FlightPlan): las estrellas cercanas se desplazan más al moverse.
var ship := Vector2.ZERO

var _stars: Array[Vector3] = []
var _dust: Array[Vector3] = []
var _rng := RandomNumberGenerator.new()


func _ready() -> void:
	_rng.seed = 7
	for i in STARS:
		_stars.append(_random_point(_rng.randf_range(0.05, 1.0)))
	for i in DUST:
		_dust.append(_random_point(_rng.randf_range(0.05, 1.0)))


func _random_point(z: float) -> Vector3:
	return Vector3(_rng.randf_range(-SPREAD, SPREAD), _rng.randf_range(-SPREAD * 0.6, SPREAD * 0.6), z)


func _process(delta: float) -> void:
	_advance(_stars, delta * speed)
	if dust > 0.01:
		_advance(_dust, delta * speed * 0.8)
	queue_redraw()


func _advance(points: Array[Vector3], dz: float) -> void:
	for i in points.size():
		var p := points[i]
		p.z -= dz
		if p.z < 0.04:
			p = _random_point(1.0)
		points[i] = p


func _project(p: Vector3, z: float) -> Vector2:
	return FlightPlan.project(Vector2(p.x, p.y), z, ship, Vector2.ZERO)


func _draw() -> void:
	var streak := 0.02 + speed * 0.05
	for i in _stars.size():
		var p := _stars[i]
		var a := _project(p, p.z)
		var b := _project(p, p.z + streak)
		var near := 1.0 - p.z
		var col: Color = STAR_COLORS[i % STAR_COLORS.size()]
		col.a = clampf(near * 1.4, 0.0, 1.0) * (1.0 - dust * 0.6)
		draw_line(b, a, col, 1.0 + 3.0 * near * near, true)
	if dust <= 0.01:
		return
	for i in _dust.size():
		var p := _dust[i]
		var col: Color = DUST_COLORS[i % DUST_COLORS.size()]
		# las muy cercanas se desvanecen y no crecen sin límite (sobredibujo en la gráfica integrada)
		col.a = dust * 0.45 * clampf((1.0 - p.z) * 1.5, 0.0, 1.0) * clampf(p.z / 0.15, 0.0, 1.0)
		draw_circle(_project(p, p.z), minf(0.05 * FlightPlan.FOCAL / p.z, 110.0), col)
