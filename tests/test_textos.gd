extends RefCounted
## Comprueba que el archivo de textos es válido: claves únicas, en MAYÚSCULAS y sin textos vacíos.

var runner: SceneTree


func setup() -> void:
	pass


func test_textos_validos() -> void:
	var f := FileAccess.open("res://data/textos/textos.csv", FileAccess.READ)
	if f == null:
		runner.fail("no se puede abrir textos.csv")
		return
	var header := f.get_csv_line()
	if header.size() < 2 or header[0] != "keys" or header[1] != "es":
		runner.fail("la cabecera debe empezar por keys,es")
	var seen := {}
	while not f.eof_reached():
		var row := f.get_csv_line()
		if row.size() < 2 or row[0] == "":
			continue
		var key := row[0]
		if seen.has(key):
			runner.fail("clave repetida: " + key)
		seen[key] = true
		if key != key.to_upper():
			runner.fail("clave no está en MAYÚSCULAS: " + key)
		if row[1].strip_edges() == "":
			runner.fail("texto vacío: " + key)
