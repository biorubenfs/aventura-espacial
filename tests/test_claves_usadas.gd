extends RefCounted
## Toda clave de texto que aparece en scripts o escenas existe en textos.csv.

var runner: SceneTree


func setup() -> void:
	pass


func _csv_keys() -> Dictionary:
	var keys := {}
	var f := FileAccess.open("res://data/textos/textos.csv", FileAccess.READ)
	f.get_csv_line()
	while not f.eof_reached():
		var row := f.get_csv_line()
		if row.size() > 0 and row[0] != "":
			keys[row[0]] = true
	return keys


func _files(dir: String, out: Array[String]) -> void:
	for d in DirAccess.get_directories_at(dir):
		_files(dir.path_join(d), out)
	for f in DirAccess.get_files_at(dir):
		if f.ends_with(".gd") or f.ends_with(".tscn"):
			out.append(dir.path_join(f))


func test_claves_existen() -> void:
	var keys := _csv_keys()
	var re := RegEx.create_from_string("\"((?:P\\d|COMUN|OBJETO)_[A-Z0-9_]*[A-Z0-9])\"")
	var files: Array[String] = []
	_files("res://scripts", files)
	_files("res://scenes", files)
	for path in files:
		for m in re.search_all(FileAccess.get_file_as_string(path)):
			if not keys.has(m.get_string(1)):
				runner.fail("%s usa la clave %s, que no está en textos.csv" % [path, m.get_string(1)])
	# claves que se construyen en el código
	var settings: Script = load("res://scripts/autoload/settings.gd")
	for bus in settings.get_script_constant_map()["BUSES"]:
		if not keys.has("COMUN_VOLUMEN_" + String(bus).to_upper()):
			runner.fail("falta COMUN_VOLUMEN_" + String(bus).to_upper())
