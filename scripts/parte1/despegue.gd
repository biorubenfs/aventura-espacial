extends Node2D
## Fin de la Parte 1: la nave suelta amarras, sale de la estación y se enciende la primera
## estrella del mapa. Después empieza la Parte 2 (o la pantalla de fin si aún no existe).

const NEXT := "res://scenes/parte2/vuelo.tscn"
const FIN_DEMO := "res://scenes/comun/fin_demo.tscn"
## Estrella del mapa de esta parte (lienzo del mapa: 90 + 40 * i, 42).
const STAR_INDEX := 0

@onready var nave: Node2D = %Nave
@onready var llama: Sprite2D = %Llama


func _ready() -> void:
	GameState.set_flag("parte1_completa")
	GameState.add_album("p1_despegue")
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
	await Dialogue.say("TUERCA", "P1_DESPEGUE_CUENTA")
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
	await Dialogue.say("DUNA", "P1_DESPEGUE_ADIOS")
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
	await Dialogue.say("DUNA", "P1_DESPEGUE_ESTRELLA")
	var title: Label = %Titulo
	title.visible = true
	title.modulate.a = 0.0
	await create_tween().tween_property(title, "modulate:a", 1.0, 0.5).finished
	await get_tree().create_timer(2.0, false).timeout
	var next := NEXT if ResourceLoader.exists(NEXT) else FIN_DEMO
	if next == NEXT:
		GameState.scenario = NEXT
	GameState.save_game()
	Scenes.change_to(next)

