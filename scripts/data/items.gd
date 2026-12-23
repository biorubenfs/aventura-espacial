class_name Items
## Catálogo de objetos que se pueden llevar en el inventario.
## desc: clave de textos.csv que dice Duna al tocar el objeto en el inventario.

const DATA := {
	"trapo": {"icon": "res://assets/art/parte1/trapo.svg", "desc": "OBJETO_TRAPO"},
	"aceitera": {"icon": "res://assets/art/parte1/aceitera.svg", "desc": "OBJETO_ACEITERA"},
	"llave": {"icon": "res://assets/art/parte1/llave_inglesa.svg", "desc": "OBJETO_LLAVE"},
	"regadera": {"icon": "res://assets/art/parte1/regadera.svg", "desc": "OBJETO_REGADERA"},
	"frutas": {"icon": "res://assets/art/parte1/frutas.svg", "desc": "OBJETO_FRUTAS"},
}


static func icon(id: String) -> Texture2D:
	return load(DATA[id].icon) if DATA.has(id) else null


static func desc(id: String) -> String:
	return DATA[id].desc if DATA.has(id) else ""
