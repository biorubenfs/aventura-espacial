class_name ConfirmDialog
extends MenuOverlay
## Pregunta de sí o no antes de algo que no se puede deshacer (salir, borrar la partida).
## Muestra el dibujo de la acción, la pregunta escrita y dos botones grandes: ✔ y ✖.
##
##   if await confirm.ask(load("res://assets/art/comun/menu_salir.svg"), "COMUN_PREGUNTA_SALIR"):

signal answered(yes: bool)

const YES_ICON := preload("res://assets/art/comun/menu_si.svg")
const NO_ICON := preload("res://assets/art/comun/menu_no.svg")

var _picture: TextureRect
var _question: Label


func _init() -> void:
	super()
	_picture = TextureRect.new()
	_picture.custom_minimum_size = Vector2(150, 150)
	_picture.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
	_picture.stretch_mode = TextureRect.STRETCH_KEEP_ASPECT_CENTERED
	_picture.size_flags_horizontal = SIZE_SHRINK_CENTER
	content.add_child(_picture)
	_question = label("", 44)
	_question.custom_minimum_size.x = 760
	_question.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	content.add_child(_question)
	var r := row(120)
	var yes := BigButton.make(YES_ICON, "COMUN_SI", 150, 44, true)
	yes.pressed.connect(func(): answered.emit(true))
	r.add_child(yes)
	var no := BigButton.make(NO_ICON, "COMUN_NO", 150, 44, true)
	no.pressed.connect(func(): answered.emit(false))
	r.add_child(no)
	content.add_child(r)


func ask(picture: Texture2D, key: String) -> bool:
	_picture.texture = picture
	_question.text = key
	open()
	var yes: bool = await answered
	close()
	return yes
