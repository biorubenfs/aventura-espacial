extends RefCounted
## Pistas progresivas: niveles a los 20, 40 y 70 s de inactividad, y tras un error.

var runner: SceneTree
var _given: Array[int] = []


func setup() -> void:
	pass


func _provider(level: int) -> void:
	_given.append(level)


func _new_hints() -> Node:
	_given.clear()
	var h: Node = load("res://scripts/autoload/hints.gd").new()
	h.provider = _provider
	return h


func _advance(h: Node, seconds: float) -> void:
	for i in int(seconds * 10.0):
		h.tick(0.1)


func test_niveles_por_tiempo() -> void:
	var h := _new_hints()
	_advance(h, 19.5)
	if not _given.is_empty():
		runner.fail("pista antes de 20 s: %s" % [_given])
	_advance(h, 1.0)
	_advance(h, 20.0)
	_advance(h, 30.0)
	if _given != [1, 2, 3]:
		runner.fail("se esperaban niveles [1, 2, 3] a los 70 s y hay %s" % [_given])
	_advance(h, 30.5)
	if _given.size() != 4 or _given[3] != 3:
		runner.fail("la pista de nivel 3 no se repite cada 30 s: %s" % [_given])
	h.free()


func test_pausa_y_reinicio() -> void:
	var h := _new_hints()
	h.paused = true
	_advance(h, 100.0)
	if not _given.is_empty():
		runner.fail("da pistas en pausa")
	h.paused = false
	_advance(h, 15.0)
	h.reset()
	_advance(h, 15.0)
	if not _given.is_empty():
		runner.fail("reset() no reinicia el contador")
	h.free()


func test_error_adelanta_pista() -> void:
	var h := _new_hints()
	h.wrong()
	_advance(h, 2.0)
	if _given != [2]:
		runner.fail("tras un error se esperaba la pista de nivel 2 enseguida y hay %s" % [_given])
	h.free()
