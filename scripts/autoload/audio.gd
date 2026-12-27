extends Node
## Efectos, bucles ambientales y música. Los sonidos se cargan de assets/sfx/<nombre>.wav
## (o de una ruta res:// completa) y se guardan en caché.

const SFX_DIR := "res://assets/sfx/"
const POOL_SIZE := 12

var _cache := {}
var _pool: Array[AudioStreamPlayer] = []
var _next := 0
var _ambient := {}
var _music: AudioStreamPlayer
var _music_name := ""
var _music_db := 0.0
## Fundido de la música en curso: se corta si llega otra orden antes de que acabe (si no, el
## fundido de apagar pararía una canción que se acaba de volver a encender).
var _music_fade: Tween


func _ready() -> void:
	for i in POOL_SIZE:
		var p := AudioStreamPlayer.new()
		p.bus = &"Efectos"
		add_child(p)
		_pool.append(p)
	_music = AudioStreamPlayer.new()
	_music.bus = &"Musica"
	add_child(_music)


func stream(sound: String) -> AudioStream:
	if not _cache.has(sound):
		var path := sound if sound.begins_with("res://") else SFX_DIR + sound + ".wav"
		_cache[sound] = load(path) if ResourceLoader.exists(path) else null
		if _cache[sound] == null:
			push_warning("Sonido no encontrado: " + path)
	return _cache[sound]


func sfx(sound: String, vol_db := 0.0, pitch_var := 0.0) -> void:
	var st := stream(sound)
	if st == null:
		return
	var p := _pool[_next]
	_next = (_next + 1) % _pool.size()
	p.stream = st
	p.volume_db = vol_db
	p.pitch_scale = 1.0 + randf_range(-pitch_var, pitch_var)
	p.play()


func _looped(sound: String) -> AudioStream:
	var st := stream(sound)
	if st is AudioStreamWAV:
		var w := (st as AudioStreamWAV).duplicate() as AudioStreamWAV
		w.loop_mode = AudioStreamWAV.LOOP_FORWARD
		w.loop_begin = 0
		w.loop_end = int(w.get_length() * w.mix_rate)
		return w
	return st


## Bucle ambiental (zumbido, vapor...). Si ya suena, no hace nada.
func ambient(sound: String, vol_db := 0.0) -> void:
	if _ambient.has(sound):
		return
	var p := AudioStreamPlayer.new()
	p.bus = &"Ambiente"
	p.stream = _looped(sound)
	p.volume_db = vol_db
	add_child(p)
	p.play()
	_ambient[sound] = p


func stop_ambient(sound: String, fade := 0.5) -> void:
	if not _ambient.has(sound):
		return
	var p: AudioStreamPlayer = _ambient[sound]
	_ambient.erase(sound)
	var tw := create_tween()
	tw.tween_property(p, "volume_db", -60.0, fade)
	tw.tween_callback(p.queue_free)


func stop_all_ambient(fade := 0.5) -> void:
	for sound in _ambient.keys():
		stop_ambient(sound, fade)


func music(sound: String, vol_db := 0.0, fade := 0.6) -> void:
	if _music_name == sound and _music.playing:
		return
	_music_name = sound
	_music_db = vol_db
	_music.stream = _looped(sound)
	_music.volume_db = -40.0
	_music.play()
	_new_music_fade().tween_property(_music, "volume_db", vol_db, fade)


func is_music_playing(sound := "") -> bool:
	return _music.playing and (sound == "" or sound == _music_name)


func stop_music(fade := 0.6) -> void:
	_music_name = ""
	var tw := _new_music_fade()
	tw.tween_property(_music, "volume_db", -60.0, fade)
	tw.tween_callback(_music.stop)


func _new_music_fade() -> Tween:
	if _music_fade:
		_music_fade.kill()
	_music_fade = create_tween()
	return _music_fade


## Baja la música mientras alguien habla.
func duck(on: bool) -> void:
	if _music.playing and _music_name != "":
		create_tween().tween_property(_music, "volume_db", _music_db - (10.0 if on else 0.0), 0.25)
