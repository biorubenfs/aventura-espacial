extends RefCounted
## Reglas del tablero de tuberías de P2E3 (PipeBoard).

var runner: SceneTree
var PB: GDScript = load("res://scripts/parte2/pipe_board.gd")


func setup() -> void:
	pass


func _check(cond: bool, msg: String) -> void:
	if not cond:
		runner.fail(msg)


func test_girar_cuatro_veces_vuelve_igual() -> void:
	for m in [PB.STRAIGHT, PB.ELBOW]:
		_check(PB.rotate_mask(m, 4) == m, "cuatro giros dejan la pieza igual")
	_check(PB.rotate_mask(PB.N, 1) == PB.E, "arriba gira a la derecha")
	_check(PB.rotate_mask(PB.W, 1) == PB.N, "izquierda gira a arriba")
	_check(PB.opposite(PB.E) == PB.W, "lo contrario de derecha es izquierda")


func test_al_empezar_no_esta_resuelto() -> void:
	var b: RefCounted = PB.new()
	_check(not b.solved(), "el tablero empieza sin resolver")
	for i in b.SOLUTION:
		_check(b.rot[i] != b.SOLUTION[i], "la pieza %d empieza mal girada" % i)
	_check(b.wrong_piece() >= 0, "hay una pieza mal girada")


func test_la_solucion_resuelve_tocando() -> void:
	var b: RefCounted = PB.new()
	for i in b.SOLUTION:
		var guard := 0
		while b.rot[i] != b.SOLUTION[i] and guard < 4:
			b.turn(i)
			guard += 1
	_check(b.solved(), "con las piezas bien giradas sale el combustible")
	_check(b.filled() == [0, 2, 3], "el combustible pasa por 0, 2 y 3")
	_check(b.wrong_piece() == -1, "ya no queda ninguna pieza mal")


func test_la_pieza_de_mas_no_importa() -> void:
	var b: RefCounted = PB.new()
	for i in b.SOLUTION:
		b.rot[i] = b.SOLUTION[i]
	for k in 4:
		b.rot[1] = k
		_check(b.solved(), "con la pieza 1 girada %d veces sigue resuelto" % k)


func test_solo_hay_un_camino() -> void:
	var b: RefCounted = PB.new()
	var solutions := 0
	for a in 4:
		for c in 4:
			for d in 4:
				for e in 4:
					b.rot = [a, c, d, e] as Array[int]
					if b.solved():
						solutions += 1
						_check(b.wrong_piece() == -1, "toda solución coincide con la esperada")
	# 4 giros de la pieza de más × 2 giros iguales de la recta
	_check(solutions == 8, "solo cambian la pieza de más y la recta (8 soluciones), hay %d" % solutions)
