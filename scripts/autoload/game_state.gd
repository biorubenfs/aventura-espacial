extends Node
## Estado persistente de la partida: escenario actual, inventario, banderas y álbum.
## Los escenarios derivan siempre su aspecto de aquí (ver Scenario.update_visuals).

signal inventory_changed
signal flags_changed

const SAVE_PATH := "user://partida.json"
const MAX_ITEMS := 4
const VERSION := 1

var scenario := ""
var inventory: Array[String] = []
var flags := {}
var album: Array[String] = []
## Ruta del guardado (las pruebas usan otra) y si se guarda (las demos no guardan).
var save_path := SAVE_PATH
var save_enabled := true


func new_game() -> void:
	scenario = ""
	inventory.clear()
	flags.clear()
	album.clear()
	inventory_changed.emit()
	flags_changed.emit()


# ---------------------------------------------------------------- inventario
func has_item(id: String) -> bool:
	return inventory.has(id)


func add_item(id: String) -> bool:
	if has_item(id) or inventory.size() >= MAX_ITEMS:
		return false
	inventory.append(id)
	inventory_changed.emit()
	return true


func remove_item(id: String) -> void:
	if inventory.has(id):
		inventory.erase(id)
		inventory_changed.emit()


# ------------------------------------------------------------------ banderas
## Las banderas se nombran p<parte>_<cosa>_<estado>, por ejemplo p1_telescopio_limpio.
func has_flag(flag: String) -> bool:
	return bool(flags.get(flag, false))


func set_flag(flag: String, value := true) -> void:
	flags[flag] = value
	flags_changed.emit()


func add_album(id: String) -> void:
	if not album.has(id):
		album.append(id)


# ------------------------------------------------------------------ guardado
func to_dict() -> Dictionary:
	return {"version": VERSION, "scenario": scenario, "inventory": inventory.duplicate(),
			"flags": flags.duplicate(), "album": album.duplicate()}


func from_dict(d: Dictionary) -> void:
	scenario = str(d.get("scenario", ""))
	inventory.clear()
	for it in d.get("inventory", []):
		inventory.append(str(it))
	flags = {}
	var f: Variant = d.get("flags", {})
	if f is Dictionary:
		for k in f:
			flags[str(k)] = f[k]
	album.clear()
	for it in d.get("album", []):
		album.append(str(it))
	inventory_changed.emit()
	flags_changed.emit()


func save_game() -> bool:
	if not save_enabled:
		return false
	var file := FileAccess.open(save_path, FileAccess.WRITE)
	if file == null:
		push_warning("No se pudo guardar la partida en " + save_path)
		return false
	file.store_string(JSON.stringify(to_dict(), "\t"))
	return true


func has_save() -> bool:
	return FileAccess.file_exists(save_path)


func load_game() -> bool:
	if not has_save():
		return false
	var data: Variant = JSON.parse_string(FileAccess.get_file_as_string(save_path))
	if not data is Dictionary:
		push_warning("Partida guardada ilegible: se ignora")
		return false
	from_dict(data)
	return true


func delete_save() -> void:
	if has_save():
		DirAccess.remove_absolute(ProjectSettings.globalize_path(save_path))
