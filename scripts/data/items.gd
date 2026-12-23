class_name Items
## Catálogo de objetos que se pueden llevar en el inventario.
## desc: clave de textos.csv que dice Duna al tocar el objeto en el inventario.

const DATA := {
	"trapo": {"icon": "res://assets/art/parte1/trapo.svg", "desc": "OBJETO_TRAPO"},
}


static func icon(id: String) -> Texture2D:
	return load(DATA[id].icon) if DATA.has(id) else null


static func desc(id: String) -> String:
	return DATA[id].desc if DATA.has(id) else ""
