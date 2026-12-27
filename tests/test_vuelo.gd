extends RefCounted
## Reglas del simulador de vuelo (FlightPlan): tramos, combustible, choques y que siempre se
## pueda esquivar y llegar.

var runner: SceneTree
var FP: GDScript = load("res://scripts/parte2/flight_plan.gd")


func setup() -> void:
	pass


func _check(cond: bool, msg: String) -> void:
	if not cond:
		runner.fail(msg)


func test_tramos_en_orden() -> void:
	_check(FP.segment_at(0.0) == &"salida", "empieza con la salida tranquila")
	_check(FP.segment_at(10.0) == &"meteoritos", "luego meteoritos")
	_check(FP.segment_at(40.0) == &"asteroides", "luego asteroides")
	_check(FP.segment_at(60.0) == &"basura", "luego basura")
	_check(FP.segment_at(85.0) == &"tormenta", "luego la tormenta")
	_check(FP.segment_at(FP.DURATION) == &"llegada", "acaba con la llegada")
	_check(FP.interval_at(3.0) == 0.0, "en la salida no hay peligros")
	_check(FP.interval_at(FP.LAST_SPAWN + 0.1) == 0.0, "al final ya no salen peligros")
	for s in FP.SEGMENTS:
		var has_hazards: bool = s[2] > 0.0
		_check(has_hazards == (FP.kinds_for(s[1]).size() > 0), "tramo %s: intervalo y peligros" % s[1])


func test_los_peligros_llegan_antes_del_final() -> void:
	for k in [FP.Kind.METEOR, FP.Kind.ASTEROID, FP.Kind.JUNK]:
		var arrive: float = FP.LAST_SPAWN + FP.travel_time(k) * (1.0 - FP.HIT_Z)
		_check(arrive < FP.DURATION, "el último peligro de tipo %d pasa antes de llegar" % k)


func test_combustible_baja_hasta_la_reserva_al_final() -> void:
	_check(is_equal_approx(FP.fuel_at(0.0), FP.FUEL_START), "empieza con el combustible inicial")
	var prev: float = FP.fuel_at(0.0)
	for i in range(1, 23):
		var f: float = FP.fuel_at(i * 5.0)
		_check(f <= prev, "el combustible nunca sube")
		prev = f
	_check(FP.fuel_at(FP.segment_start(&"tormenta")) > FP.RESERVE, "en la tormenta aún no hay reserva")
	_check(FP.fuel_at(FP.DURATION) < FP.RESERVE, "al llegar está en la reserva")
	_check(FP.fuel_at(FP.DURATION) > 0.0, "nunca se queda a cero")


func test_siempre_da_tiempo_a_esquivar() -> void:
	# el aviso del radar empieza a z = 0.75; apartarse lo justo debe costar mucho menos
	for k in [FP.Kind.METEOR, FP.Kind.ASTEROID, FP.Kind.JUNK]:
		var need: float = (FP.radius(k) + FP.SHIP_RADIUS) / FP.SHIP_SPEED
		var warn: float = FP.travel_time(k) * (0.75 - FP.HIT_Z)
		_check(need < warn * 0.4, "tipo %d: %.2f s para esquivar con %.2f s de aviso" % [k, need, warn])


func test_choque_y_direccion_para_esquivar() -> void:
	var ship := Vector2(0.2, 0.1)
	_check(FP.hits(ship, FP.Kind.ASTEROID, ship), "un peligro justo delante choca")
	_check(not FP.hits(ship + Vector2(0.8, 0), FP.Kind.ASTEROID, ship), "uno lejos no choca")
	for pos in [Vector2(0.25, 0.1), Vector2(0.2, 0.15), Vector2(1, 0), Vector2(-1, -1)]:
		for s in [ship, Vector2(1, 0), Vector2(-1, 1), Vector2(1, -1)]:
			var dir: Vector2 = FP.dodge_direction(pos, s)
			var after: Vector2 = FP.clamp_ship(s + dir * 0.5)
			_check(not FP.hits(pos, FP.Kind.JUNK, after) or after.distance_to(pos) > s.distance_to(pos),
					"apartarse de %s desde %s aleja el peligro" % [pos, s])
	var edge: Vector2 = FP.dodge_direction(Vector2(1, 0), Vector2(1, 0))
	_check(edge != Vector2.RIGHT, "en el borde no manda salir de la zona de vuelo")


func test_la_nave_no_se_sale_ni_va_demasiado_rapido() -> void:
	var s: Vector2 = FP.steer(Vector2.ZERO, Vector2(10, 0), 0.1)
	_check(is_equal_approx(s.x, FP.SHIP_SPEED * 0.1), "velocidad limitada")
	s = Vector2.ZERO
	for i in 100:
		s = FP.steer(s, Vector2(10, -10), 0.1)
	_check(s == Vector2(FP.SHIP_LIMIT, -FP.SHIP_LIMIT), "se queda en la esquina, sin salirse")


func test_proyeccion() -> void:
	var c := Vector2(960, 380)
	_check(FP.project(Vector2(0.3, 0.3), 0.5, Vector2(0.3, 0.3), c) == c, "lo que está delante sale en el centro")
	var far: Vector2 = FP.project(Vector2(0.5, 0), 1.0, Vector2.ZERO, c)
	var near: Vector2 = FP.project(Vector2(0.5, 0), 0.2, Vector2.ZERO, c)
	_check(near.x - c.x > far.x - c.x, "al acercarse se aleja del centro (perspectiva)")
	_check(FP.screen_radius(FP.Kind.METEOR, 0.2) > FP.screen_radius(FP.Kind.METEOR, 0.8), "y se ve más grande")
