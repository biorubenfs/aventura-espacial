extends Node
## Pistas escalonadas por inactividad (docs/diseno.md):
##   nivel 1 a los 20 s sin avanzar, nivel 2 a los 40 s, nivel 3 a los 70 s.
## Equivocarse adelanta directamente al nivel 2. Tras el nivel 3, se repite cada 30 s.
## Cada escenario fija `provider`, una función (puede ser corrutina) que recibe el nivel.

const LEVELS := [20.0, 40.0, 70.0]

var provider: Callable
var paused := false
## Acelera el reloj (pruebas).
var time_scale := 1.0
var level := 0
var idle := 0.0
var _running := false


func reset() -> void:
	idle = 0.0
	level = 0


func clear() -> void:
	provider = Callable()
	_running = false  # si se sale del escenario a mitad de una pista, esa pista no termina nunca
	reset()


## El jugador se ha equivocado: la siguiente pista será de nivel 2, enseguida.
func wrong() -> void:
	if level < 1:
		level = 1
	idle = maxf(idle, LEVELS[1] - 1.5)


func _process(delta: float) -> void:
	tick(delta)


func tick(delta: float) -> void:
	if paused or _running or not provider.is_valid():
		return
	idle += delta * time_scale
	if level < LEVELS.size() and idle >= LEVELS[level]:
		level += 1
		_give(level)
		if level == LEVELS.size():
			idle = LEVELS[1]
			level = LEVELS.size() - 1


func _give(l: int) -> void:
	_running = true
	await provider.call(l)
	_running = false
