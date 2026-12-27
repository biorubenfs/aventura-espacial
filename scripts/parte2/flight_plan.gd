class_name FlightPlan
extends RefCounted
## Guion y reglas del simulador de vuelo (P2E1), sin gráficos: tramos, combustible, progreso,
## proyección en falso 3D y choques. Lo usa scripts/parte2/vuelo.gd y lo prueba tests/test_vuelo.gd.
##
## Espacio del juego: la nave se mueve en el cuadrado [-1, 1]² (x a la derecha, y hacia abajo).
## Cada peligro tiene una posición en ese mismo plano y una profundidad z: nace en z = 1 (al fondo)
## y se acerca hasta z = 0 (la pantalla). Al pasar por HIT_Z se comprueba si toca la nave.

enum Kind { METEOR, ASTEROID, JUNK }

## Tramos del viaje: [inicio en s, nombre, segundos entre peligros (0 = ninguno)].
const SEGMENTS := [
	[0.0, &"salida", 0.0],
	[8.0, &"meteoritos", 2.4],
	[33.0, &"asteroides", 3.2],
	[58.0, &"basura", 2.8],
	[80.0, &"tormenta", 3.4],
	[98.0, &"llegada", 0.0],
]
## Duración del vuelo (s). Con las frases de la entrada y la llegada, unos 2 minutos.
const DURATION := 110.0
## Los peligros que nacen después de este momento ya no llegarían antes del final.
const LAST_SPAWN := 96.0
const FUEL_START := 0.55
const FUEL_END := 0.08
## Por debajo de este nivel se enciende la luz de reserva.
const RESERVE := 0.14
## Momentos en que cruza un cometa por el fondo (solo decorado).
const COMET_TIMES := [20.0, 68.0]

const SHIP_LIMIT := 1.0
## Velocidad máxima de la nave (unidades por segundo).
const SHIP_SPEED := 1.4
const SHIP_RADIUS := 0.15
const HIT_Z := 0.12
## Distancia focal de la proyección (px).
const FOCAL := 330.0


static func segment_index(t: float) -> int:
	var idx := 0
	for i in SEGMENTS.size():
		if t >= SEGMENTS[i][0]:
			idx = i
	return idx


static func segment_at(t: float) -> StringName:
	return SEGMENTS[segment_index(t)][1]


static func segment_start(name: StringName) -> float:
	for s in SEGMENTS:
		if s[1] == name:
			return s[0]
	return -1.0


## Segundos hasta el siguiente peligro (0 = en este tramo no hay).
static func interval_at(t: float) -> float:
	if t > LAST_SPAWN:
		return 0.0
	return SEGMENTS[segment_index(t)][2]


## Qué peligros salen en cada tramo.
static func kinds_for(segment: StringName) -> Array[int]:
	match segment:
		&"meteoritos":
			return [Kind.METEOR]
		&"asteroides":
			return [Kind.ASTEROID]
		&"basura":
			return [Kind.JUNK]
		&"tormenta":
			return [Kind.ASTEROID, Kind.METEOR]
	return []


## Combustible (1 lleno, 0 vacío): baja poco a poco y llega a la reserva al final.
## Solo cuenta la historia: los choques no lo gastan.
static func fuel_at(t: float) -> float:
	return lerpf(FUEL_START, FUEL_END, clampf(t / DURATION, 0.0, 1.0))


static func progress_at(t: float) -> float:
	return clampf(t / DURATION, 0.0, 1.0)


static func radius(kind: int) -> float:
	match kind:
		Kind.METEOR:
			return 0.11
		Kind.ASTEROID:
			return 0.24
	return 0.17


## Segundos que tarda un peligro en llegar desde el fondo hasta la pantalla.
static func travel_time(kind: int) -> float:
	match kind:
		Kind.METEOR:
			return 3.0
		Kind.ASTEROID:
			return 5.0
	return 4.4


## Posición en pantalla de un punto del espacio a la profundidad z, visto desde la nave.
static func project(pos: Vector2, z: float, ship: Vector2, center: Vector2) -> Vector2:
	return center + (pos - ship) * FOCAL / maxf(z, 0.01)


## Radio en pantalla (px) de un peligro a la profundidad z.
static func screen_radius(kind: int, z: float) -> float:
	return radius(kind) * FOCAL / maxf(z, 0.01)


static func hits(pos: Vector2, kind: int, ship: Vector2) -> bool:
	return pos.distance_to(ship) < radius(kind) + SHIP_RADIUS


static func clamp_ship(v: Vector2) -> Vector2:
	return v.clamp(Vector2(-SHIP_LIMIT, -SHIP_LIMIT), Vector2(SHIP_LIMIT, SHIP_LIMIT))


## Hacia dónde apartarse de un peligro (una de las 4 flechas): la que más lo aleja sin salirse.
static func dodge_direction(pos: Vector2, ship: Vector2) -> Vector2:
	var best := Vector2.RIGHT
	var best_d := -1.0
	for dir: Vector2 in [Vector2.LEFT, Vector2.RIGHT, Vector2.UP, Vector2.DOWN]:
		var d := clamp_ship(ship + dir * 0.5).distance_to(pos)
		if d > best_d + 0.001:
			best_d = d
			best = dir
	return best


## Mueve la nave hacia `target` sin pasar de la velocidad máxima.
static func steer(ship: Vector2, target: Vector2, delta: float) -> Vector2:
	return clamp_ship(ship.move_toward(clamp_ship(target), SHIP_SPEED * delta))
