class_name PipeBoard
extends RefCounted
## Reglas del tablero de tuberías de P2E3 (sin gráficos; pruebas en tests/test_tuberias.gd).
##
## Tablero de 2×2 casillas (0 1 / 2 3). El combustible entra por la izquierda de la casilla 0 y
## tiene que salir por la derecha de la casilla 3. Cada toque gira una pieza un cuarto de vuelta
## en el sentido de las agujas del reloj. Solo hay un camino: 0 (codo) → 2 (codo) → 3 (recta);
## la casilla 1 es una pieza de más.

## Lados de una casilla (máscara de bits).
const N := 1
const E := 2
const S := 4
const W := 8

const COLS := 2
const ROWS := 2
## Piezas sin girar: recta = arriba-abajo; codo = arriba-derecha.
const STRAIGHT := N | S
const ELBOW := N | E
const KINDS: Array[int] = [ELBOW, ELBOW, ELBOW, STRAIGHT]
## Giros al empezar: ninguna pieza del camino está bien puesta.
const START: Array[int] = [0, 1, 2, 0]
## Giros de la solución (las piezas del camino).
const SOLUTION := {0: 2, 2: 0, 3: 1}
const ENTRY_CELL := 0
const ENTRY_SIDE := W
const EXIT_CELL := 3
const EXIT_SIDE := E

var rot: Array[int] = START.duplicate()


## Lados abiertos de la casilla i con su giro actual.
func openings(i: int) -> int:
	return rotate_mask(KINDS[i], rot[i])


static func rotate_mask(mask: int, turns: int) -> int:
	var m := mask
	for _k in posmod(turns, 4):
		m = ((m << 1) | (m >> 3)) & 15
	return m


func turn(i: int) -> void:
	rot[i] = (rot[i] + 1) % 4


static func opposite(side: int) -> int:
	return rotate_mask(side, 2)


## Casilla vecina por un lado, o -1 si se sale del tablero.
static func neighbor(i: int, side: int) -> int:
	var c := i % COLS
	var r := i / COLS
	match side:
		N: r -= 1
		S: r += 1
		E: c += 1
		W: c -= 1
	if c < 0 or c >= COLS or r < 0 or r >= ROWS:
		return -1
	return r * COLS + c


## Casillas a las que llega el combustible desde la entrada.
func filled() -> Array[int]:
	var out: Array[int] = []
	if openings(ENTRY_CELL) & ENTRY_SIDE == 0:
		return out
	var todo: Array[int] = [ENTRY_CELL]
	while not todo.is_empty():
		var i: int = todo.pop_back()
		if out.has(i):
			continue
		out.append(i)
		for side in [N, E, S, W]:
			if openings(i) & side == 0:
				continue
			var n := neighbor(i, side)
			if n >= 0 and not out.has(n) and openings(n) & opposite(side) != 0:
				todo.append(n)
	return out


func solved() -> bool:
	return filled().has(EXIT_CELL) and openings(EXIT_CELL) & EXIT_SIDE != 0


## Una pieza del camino que aún está mal girada (para las pistas), o -1.
func wrong_piece() -> int:
	for i in SOLUTION:
		if openings(i) != rotate_mask(KINDS[i], SOLUTION[i]):
			return i
	return -1
