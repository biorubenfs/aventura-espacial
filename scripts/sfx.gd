class_name Sfx
extends Node
## Reproductor sencillo de efectos: un pequeño grupo de AudioStreamPlayer reutilizables.

const DIR := "res://assets/sfx/"
const NAMES := ["step", "beep1", "beep2", "beep3", "beep4", "hmm", "happy", "giggle", "boing",
		"hiss", "clank", "sparkle", "pickup", "whoosh", "hum", "creak", "bubble", "tap"]

var _streams := {}
var _pool: Array[AudioStreamPlayer] = []
var _next := 0


func _ready() -> void:
	for n in NAMES:
		_streams[n] = load(DIR + n + ".wav")
	for i in 12:
		var p := AudioStreamPlayer.new()
		add_child(p)
		_pool.append(p)


func play(sound: String, vol_db := 0.0, pitch_var := 0.0) -> void:
	var p := _pool[_next]
	_next = (_next + 1) % _pool.size()
	p.stream = _streams[sound]
	p.volume_db = vol_db
	p.pitch_scale = 1.0 + randf_range(-pitch_var, pitch_var)
	p.play()


## Sonido en bucle (zumbido de la nave, vapor...). Devuelve el reproductor para pararlo.
func loop(sound: String, vol_db := 0.0) -> AudioStreamPlayer:
	var st := (_streams[sound] as AudioStreamWAV).duplicate() as AudioStreamWAV
	st.loop_mode = AudioStreamWAV.LOOP_FORWARD
	st.loop_begin = 0
	st.loop_end = int(st.get_length() * st.mix_rate)
	var p := AudioStreamPlayer.new()
	p.stream = st
	p.volume_db = vol_db
	add_child(p)
	p.play()
	return p
