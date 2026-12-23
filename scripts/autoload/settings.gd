extends Node
## Opciones para personas adultas: volúmenes por bus y subtítulos.

const PATH := "user://ajustes.cfg"
const BUSES := ["Musica", "Voz", "Efectos", "Ambiente"]

var volumes := {"Musica": 0.7, "Voz": 1.0, "Efectos": 0.9, "Ambiente": 0.7}
var subtitles := true


func _ready() -> void:
	TranslationServer.set_locale("es")
	load_settings()
	apply()


func _unhandled_key_input(event: InputEvent) -> void:
	if event.pressed and not event.echo and event.keycode == KEY_F11:
		var full := DisplayServer.window_get_mode() == DisplayServer.WINDOW_MODE_FULLSCREEN
		DisplayServer.window_set_mode(DisplayServer.WINDOW_MODE_WINDOWED if full
				else DisplayServer.WINDOW_MODE_FULLSCREEN)


func set_volume(bus: String, value: float) -> void:
	volumes[bus] = clampf(value, 0.0, 1.0)
	apply()
	save_settings()


func set_subtitles(on: bool) -> void:
	subtitles = on
	save_settings()


func apply() -> void:
	for bus in volumes:
		var idx := AudioServer.get_bus_index(bus)
		if idx >= 0:
			AudioServer.set_bus_volume_db(idx, linear_to_db(maxf(volumes[bus], 0.0001)))


func load_settings() -> void:
	var cfg := ConfigFile.new()
	if cfg.load(PATH) != OK:
		return
	for bus in BUSES:
		volumes[bus] = float(cfg.get_value("audio", bus, volumes[bus]))
	subtitles = bool(cfg.get_value("texto", "subtitulos", subtitles))


func save_settings() -> void:
	var cfg := ConfigFile.new()
	for bus in volumes:
		cfg.set_value("audio", bus, volumes[bus])
	cfg.set_value("texto", "subtitulos", subtitles)
	cfg.save(PATH)
