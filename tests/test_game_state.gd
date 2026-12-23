extends RefCounted
## Estado de partida: inventario, banderas, álbum, guardar y cargar.

var runner: SceneTree


func setup() -> void:
	pass


func _new_state() -> Node:
	var gs: Node = load("res://scripts/autoload/game_state.gd").new()
	gs.save_path = "user://prueba_partida.json"
	gs.new_game()
	return gs


func test_inventario_maximo_y_sin_duplicados() -> void:
	var gs := _new_state()
	if not gs.add_item("trapo"):
		runner.fail("no deja añadir el primer objeto")
	if gs.add_item("trapo"):
		runner.fail("deja añadir un objeto repetido")
	for id in ["a", "b", "c"]:
		gs.add_item(id)
	if gs.add_item("e"):
		runner.fail("deja pasar de %d objetos" % gs.MAX_ITEMS)
	gs.remove_item("trapo")
	if gs.has_item("trapo") or gs.inventory.size() != 3:
		runner.fail("remove_item no quita el objeto")
	gs.free()


func test_banderas() -> void:
	var gs := _new_state()
	if gs.has_flag("x"):
		runner.fail("bandera inexistente da true")
	gs.set_flag("x")
	if not gs.has_flag("x"):
		runner.fail("set_flag no la activa")
	gs.set_flag("x", false)
	if gs.has_flag("x"):
		runner.fail("set_flag(false) no la desactiva")
	gs.free()


func test_guardar_y_cargar() -> void:
	var gs := _new_state()
	gs.scenario = "res://scenes/parte1/puente.tscn"
	gs.add_item("trapo")
	gs.set_flag("p1_intro_vista")
	gs.add_album("p1_revelacion")
	if not gs.save_game():
		runner.fail("save_game devuelve false")
	var other := _new_state()
	if not other.load_game():
		runner.fail("load_game devuelve false")
	if other.scenario != gs.scenario or not other.has_item("trapo") \
			or not other.has_flag("p1_intro_vista") or not "p1_revelacion" in other.album:
		runner.fail("la partida cargada no coincide: %s" % other.to_dict())
	other.delete_save()
	if other.has_save():
		runner.fail("delete_save no borra la partida")
	gs.free()
	other.free()


func test_guardado_desactivado() -> void:
	var gs := _new_state()
	gs.save_enabled = false
	gs.delete_save()
	gs.save_game()
	if gs.has_save():
		runner.fail("guarda aunque save_enabled es false")
	gs.free()
