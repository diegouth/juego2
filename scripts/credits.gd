extends Control
## Créditos: foto y nombre del integrante, versión y atribución de motor,
## tipografía, gráficos, audio y herramientas.

const LINES := """[b]LA LLAVE DEL LABERINTO[/b]  ·  v1.0.0
Juego 2D de laberintos: llave, puerta, pinchos, enemigos y monedas.
Proyecto de desarrollo de videojuegos · UT Hermosillo.

[color=#f2c14e]MOTOR[/color]
Godot Engine 4.7.2 — MIT License
© Godot Engine contributors — godotengine.org

[color=#f2c14e]TIPOGRAFÍA[/color]
"Press Start 2P" — SIL Open Font License 1.1.
Autoría: The Press Start 2P Project Authors.

[color=#f2c14e]GRÁFICOS[/color]
Personaje, muros, pinchos, llave, puerta, monedas y enemigo
dibujados por código con CanvasItem (sin sprites externos).
Autoría del equipo · CC0 1.0.

[color=#f2c14e]MÚSICA Y EFECTOS[/color]
Sintetizados con tools/gen_audio.py (ondas cuadradas y ruido).
Autoría del equipo · CC0 1.0.

[color=#f2c14e]CÓDIGO Y HERRAMIENTAS[/color]
Código MIT (LICENSE). Git/GitHub con ramas y Pull Requests,
GDScript, gdtoolkit, k6, SQLite y FFmpeg.

[color=#f2c14e]EVIDENCIAS[/color]
README.md · docs/ · Release v1.0.0
"""


func _ready() -> void:
	set_anchors_preset(Control.PRESET_FULL_RECT)
	AuditLog.log_event("credits_opened", "v%s" % GameState.VERSION)

	var title := UiKit.label("CRÉDITOS", 16, UiKit.GOLD)
	title.position = Vector2(0, 8)
	title.size = Vector2(640, 26)
	add_child(title)

	var frame := Control.new()
	frame.position = Vector2(29, 55)
	frame.size = Vector2(108, 144)
	frame.clip_contents = true
	add_child(frame)

	var photo := TextureRect.new()
	photo.texture = load("res://assets/images/integrante.png")
	photo.set_anchors_and_offsets_preset(Control.PRESET_FULL_RECT)
	photo.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
	photo.stretch_mode = TextureRect.STRETCH_KEEP_ASPECT_COVERED
	frame.add_child(photo)

	var caption := UiKit.label("FOTO DEL EQUIPO", 5, UiKit.DIM)
	caption.position = Vector2(28, 203)
	caption.size = Vector2(110, 10)
	add_child(caption)

	var name := UiKit.label("DIEGO ALEJANDRO FRANCO PARTIDA", 8, UiKit.GOLD)
	name.position = Vector2(154, 54)
	name.size = Vector2(458, 14)
	name.horizontal_alignment = HORIZONTAL_ALIGNMENT_LEFT
	add_child(name)

	var role := UiKit.label(
		"Programación · diseño de niveles · arte · audio · pruebas · documentación", 6, UiKit.DIM
	)
	role.position = Vector2(154, 72)
	role.size = Vector2(458, 24)
	role.horizontal_alignment = HORIZONTAL_ALIGNMENT_LEFT
	role.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	add_child(role)

	var panel := ScrollContainer.new()
	panel.position = Vector2(154, 100)
	panel.size = Vector2(458, 198)
	panel.add_theme_constant_override("scrollbar_width", 6)
	panel.horizontal_scroll_mode = ScrollContainer.SCROLL_MODE_DISABLED
	add_child(panel)

	var text := RichTextLabel.new()
	text.bbcode_enabled = true
	text.fit_content = true
	text.scroll_active = false
	text.custom_minimum_size = Vector2(442, 0)
	text.add_theme_font_override("normal_font", UiKit.FONT)
	text.add_theme_font_override("bold_font", UiKit.FONT)
	text.add_theme_font_size_override("normal_font_size", 6)
	text.add_theme_font_size_override("bold_font_size", 6)
	text.add_theme_constant_override("line_separation", 4)
	text.add_theme_color_override("default_color", UiKit.INK)
	text.text = LINES
	panel.add_child(text)

	var back := UiKit.button("VOLVER")
	back.position = Vector2(235, 306)
	back.pressed.connect(
		func() -> void: get_tree().change_scene_to_file("res://scenes/main_menu.tscn")
	)
	add_child(back)
	back.grab_focus()

	var footer := UiKit.label(
		"v%s  ·  RELEASE v1.0.0  ·  CC0 / MIT / OFL" % GameState.VERSION, 5, Color("5f677f")
	)
	footer.position = Vector2(0, 340)
	footer.size = Vector2(640, 10)
	add_child(footer)


func _draw() -> void:
	draw_rect(Rect2(0, 0, 640, 360), UiKit.BG)
	# Marco dorado de la foto.
	draw_rect(Rect2(26, 52, 114, 150), UiKit.GOLD)
	draw_rect(Rect2(29, 55, 108, 144), Color("2f3547"))
