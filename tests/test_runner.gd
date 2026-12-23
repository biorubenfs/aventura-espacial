extends SceneTree
## Ejecuta las pruebas de lógica sin gráficos:
##   .tools/godot --headless --path . --script res://tests/test_runner.gd
## Busca archivos tests/test_*.gd; cada función test_*() es una prueba.
## Una prueba falla si llama a fail() o si un assert_*() no se cumple.

var _failures: Array[String] = []
var _current := ""


func _init() -> void:
	var total := 0
	for f in DirAccess.get_files_at("res://tests"):
		if not (f.begins_with("test_") and f.ends_with(".gd")) or f == "test_runner.gd":
			continue
		var suite: Object = load("res://tests/" + f).new()
		if suite.has_method("setup"):
			suite.runner = self
		for m in suite.get_method_list():
			if m.name.begins_with("test_"):
				total += 1
				_current = "%s::%s" % [f, m.name]
				suite.call(m.name)
	print("Pruebas: %d, fallos: %d" % [total, _failures.size()])
	for msg in _failures:
		printerr("  FALLO ", msg)
	quit(1 if _failures.size() > 0 else 0)


func fail(msg: String) -> void:
	_failures.append("%s: %s" % [_current, msg])
