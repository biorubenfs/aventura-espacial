class_name OptionsPanel
extends MenuOverlay
## Opciones para personas adultas: volúmenes por bus y subtítulos (ver Settings).
## Se usa desde el menú principal y desde el menú de pausa.

signal closed


func _init() -> void:
	super()
	content.add_theme_constant_override("separation", 18)
	content.add_child(label(tr("COMUN_OPCIONES"), 52))
	for bus in Settings.BUSES:
		var r := HBoxContainer.new()
		r.add_theme_constant_override("separation", 24)
		var l := label(tr("COMUN_VOLUMEN_" + bus.to_upper()), 36)
		l.horizontal_alignment = HORIZONTAL_ALIGNMENT_LEFT
		l.custom_minimum_size.x = 300
		r.add_child(l)
		var s := HSlider.new()
		s.min_value = 0.0
		s.max_value = 1.0
		s.step = 0.05
		s.value = Settings.volumes[bus]
		s.custom_minimum_size = Vector2(420, 40)
		s.size_flags_vertical = SIZE_SHRINK_CENTER
		s.value_changed.connect(func(v: float): Settings.set_volume(bus, v))
		r.add_child(s)
		content.add_child(r)
	var sub := CheckButton.new()
	sub.text = tr("COMUN_SUBTITULOS")
	sub.button_pressed = Settings.subtitles
	for c in ["font_color", "font_pressed_color", "font_hover_color", "font_hover_pressed_color"]:
		sub.add_theme_color_override(c, INK)
	sub.toggled.connect(Settings.set_subtitles)
	content.add_child(sub)
	var back := Button.new()
	back.text = tr("COMUN_VOLVER")
	back.size_flags_horizontal = SIZE_SHRINK_CENTER
	back.custom_minimum_size = Vector2(240, 0)
	back.pressed.connect(func():
		close()
		closed.emit())
	content.add_child(back)
