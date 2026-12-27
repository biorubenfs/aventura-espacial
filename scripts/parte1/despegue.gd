extends Node2D
## Fin de una parte: la nave despega, sale de la estación y se enciende la estrella de esa parte
## en el mapa. Después empieza la parte siguiente (o la pantalla de fin si aún no existe).
## La usan scenes/parte1/despegue.tscn y scenes/parte2/despegue.tscn (cambian los @export).

const FIN_DEMO := "res://scenes/comun/fin_demo.tscn"
## Estrella 0 del mapa en pantalla; cada estrella siguiente está 40 px más a la derecha en el
## lienzo del mapa, que se dibuja a escala 3,2.
const STAR_0 := Vector2(768, 286)
const STAR_STEP := 128.0

@export_file("*.tscn") var next_scene := "res://scenes/parte2/vuelo.tscn"
## Estrella del mapa de esta parte (0 = la primera).
@export var star_index := 0
@export var part_flag := "parte1_completa"
@export var album_id := "p1_despegue"
@export var count_key := "P1_DESPEGUE_CUENTA"
@export var bye_key := "P1_DESPEGUE_ADIOS"
@export var star_key := "P1_DESPEGUE_ESTRELLA"

@onready var nave: Node2D = %Nave
@onready var llama: Sprite2D = %Llama


func _ready() -> void:
	GameState.set_flag(part_flag)
	GameState.add_album(album_id)
	%Estrella.position = STAR_0 + Vector2(STAR_STEP * star_index, 0)
	%Brillo.position = %Estrella.position
	for i in star_index:  # las estrellas de las partes anteriores ya están encendidas
		var old := (%Estrella as Sprite2D).duplicate() as Sprite2D
		old.visible = true
		old.position = STAR_0 + Vector2(STAR_STEP * i, 0)
		%Mapa.add_child(old)
	for a in OS.get_cmdline_user_args():
		if a.begins_with("--demo"):
			Dialogue.speed = 8.0
			Dialogue.auto_advance = true
			GameState.save_enabled = false
	Audio.ambient("motor", -16.0)
	await get_tree().create_timer(0.8, false).timeout
	await _sequence()


func _process(_delta: float) -> void:
	var t := Time.get_ticks_msec() / 1000.0
	if llama.visible:
		llama.scale = Vector2(1.0 + 0.15 * sin(t * 30.0), 1.0 + 0.1 * sin(t * 23.0))


func _sequence() -> void:
	await Dialogue.say("TUERCA", count_key)
	llama.visible = true
	llama.scale = Vector2.ZERO
	Audio.sfx("despegue", 0.0)
	var base := nave.position
	var tw := create_tween()
	for i in 10:
		tw.tween_property(nave, "position", base + Vector2(randf_range(-5, 5), randf_range(-5, 5)), 0.05)
	await tw.finished
	tw = create_tween().set_parallel(true)
	tw.tween_property(nave, "position", Vector2(2500, 180), 3.0).set_trans(Tween.TRANS_QUAD).set_ease(Tween.EASE_IN)
	tw.tween_property(nave, "scale", Vector2(0.5, 0.5), 3.0)
	tw.tween_property(nave, "rotation", -0.2, 3.0)
	tw.tween_property(%Estacion, "scale", Vector2(0.7, 0.7), 3.0)
	tw.tween_property(%Estacion, "position", %Estacion.position + Vector2(-420, 60), 3.0)
	await get_tree().create_timer(1.5, false).timeout
	await Dialogue.say("DUNA", bye_key)
	if tw.is_running():
		await tw.finished
	Audio.stop_ambient("motor", 1.0)
	# el mapa de la nave: se enciende la primera estrella
	var map: CanvasItem = %Mapa
	map.visible = true
	map.modulate.a = 0.0
	await create_tween().tween_property(map, "modulate:a", 1.0, 0.6).finished
	var star: Sprite2D = %Estrella
	star.visible = true
	star.scale = Vector2.ZERO
	Audio.sfx("estrella", 0.0)
	await create_tween().tween_property(star, "scale", Vector2(3.2, 3.2), 0.6).set_trans(Tween.TRANS_ELASTIC) \
			.set_ease(Tween.EASE_OUT).finished
	%Brillo.visible = true
	await Dialogue.say("DUNA", star_key)
	var title: Label = %Titulo
	title.visible = true
	title.modulate.a = 0.0
	await create_tween().tween_property(title, "modulate:a", 1.0, 0.5).finished
	await get_tree().create_timer(2.0, false).timeout
	var next := next_scene if ResourceLoader.exists(next_scene) else FIN_DEMO
	if next == next_scene:
		GameState.scenario = next_scene
	GameState.save_game()
	Scenes.change_to(next)

