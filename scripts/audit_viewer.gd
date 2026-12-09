extends Control
## Visor de trazabilidad y auditoría: muestra los eventos de la sesión con su
## cadena de hashes SHA-256 y permite comprobar que no se alteró el registro.

const LABELS := {
	"session_start": "SESION",
	"menu_opened": "MENU",
	"run_started": "INICIO",
	"level_loaded": "NIVEL",
	"coin_collected": "MONEDA",
	"key_collected": "LLAVE",
	"damage": "DANO",
	"player_down": "SIN VIDA",
	"level_completed": "PUERTA",
	"game_won": "VICTORIA",
	"run_finished": "FIN",
	"end_screen_shown": "FIN UI",
	"run_abandoned": "ABANDONO",
	"door_locked": "CERRADA",
	"credits_opened": "CREDITOS",
	"audit_viewed": "AUDITORIA",
}

var _session_label: Label
var _status_label: Label
var _path_label: Label
var _table: RichTextLabel
var _shown_path := ""
var _shown_count := 0


func _ready() -> void:
	set_anchors_preset(Control.PRESET_FULL_RECT)
	AuditLog.log_event("audit_viewed", "visor abierto")

	var title := UiKit.label("TRAZABILIDAD Y AUDITORÍA", 14, UiKit.GOLD)
	title.position = Vector2(0, 8)
	title.size = Vector2(640, 20)
	add_child(title)

	_session_label = UiKit.label("", 6, UiKit.INK)
	_session_label.position = Vector2(16, 30)
	_session_label.size = Vector2(608, 10)
	_session_label.horizontal_alignment = HORIZONTAL_ALIGNMENT_LEFT
	add_child(_session_label)

	_status_label = UiKit.label("", 6, UiKit.GOLD)
	_status_label.position = Vector2(16, 42)
	_status_label.size = Vector2(608, 10)
	_status_label.horizontal_alignment = HORIZONTAL_ALIGNMENT_LEFT
	add_child(_status_label)

	_path_label = UiKit.label("", 4, UiKit.DIM)
	_path_label.position = Vector2(16, 56)
	_path_label.size = Vector2(608, 8)
	_path_label.horizontal_alignment = HORIZONTAL_ALIGNMENT_LEFT
	add_child(_path_label)

	var panel := ScrollContainer.new()
	panel.position = Vector2(16, 70)
	panel.size = Vector2(608, 236)
	panel.add_theme_constant_override("scrollbar_width", 6)
	panel.horizontal_scroll_mode = ScrollContainer.SCROLL_MODE_DISABLED
	add_child(panel)

	_table = RichTextLabel.new()
	_table.bbcode_enabled = true
	_table.fit_content = true
	_table.scroll_active = false
	_table.custom_minimum_size = Vector2(590, 0)
	_table.add_theme_font_override("normal_font", UiKit.FONT)
	_table.add_theme_font_size_override("normal_font_size", 5)
	_table.add_theme_constant_override("line_separation", 3)
	_table.add_theme_color_override("default_color", UiKit.INK)
	panel.add_child(_table)

	var refresh := UiKit.button("ACTUALIZAR")
	refresh.position = Vector2(145, 316)
	refresh.custom_minimum_size = Vector2(160, 24)
	refresh.pressed.connect(_refresh)
	add_child(refresh)

	var back := UiKit.button("VOLVER")
	back.position = Vector2(335, 316)
	back.custom_minimum_size = Vector2(160, 24)
	back.pressed.connect(
		func() -> void: get_tree().change_scene_to_file("res://scenes/main_menu.tscn")
	)
	add_child(back)
	back.grab_focus()

	_refresh()


func _refresh() -> void:
	var list: Array = AuditLog.events
	var path := AuditLog.log_path
	# Si la sesión actual solo tiene el arranque y la visita al visor, se muestra
	# la última sesión jugada (lo que hace útil la captura de evidencia).
	if list.size() <= 2:
		var files := AuditLog.session_files()
		for i in range(files.size() - 1, -1, -1):
			if files[i] != AuditLog.log_path:
				path = files[i]
				list = AuditLog.read_events(path)
				break
	_shown_path = path
	_shown_count = list.size()
	var chain_ok := AuditLog.verify_events(list)
	_session_label.text = "SESIÓN %s" % path.get_file().get_basename().replace("session-", "")
	_status_label.text = (
		"CADENA %s  ·  %d EVENTOS  ·  %s"
		% [
			"VERIFICADA" if chain_ok else "ALTERADA",
			list.size(),
			"OK" if chain_ok else "REVISAR",
		]
	)
	_status_label.add_theme_color_override("font_color", Color("7fd1ae") if chain_ok else UiKit.RED)
	_path_label.text = "ARCHIVO %s" % _short_path(path)

	var lines: Array[String] = []
	lines.append("[color=#f2c14e]SEQ  HORA      EVENTO         NIV  PTS   VID[/color]")
	lines.append("[color=#3a4055]-----------------------------------------------[/color]")
	var start := maxi(list.size() - 24, 0)
	if start > 0:
		lines.append("[color=#9aa0b5]... %d evento(s) anteriores ...[/color]" % start)
	for i in range(start, list.size()):
		var ev: Dictionary = list[i]
		var event_name := str(ev.get("event", "?"))
		var label := str(LABELS.get(event_name, event_name.to_upper()))
		var color := _color_for(event_name)
		var hhmmss := Time.get_time_string_from_unix_time(int(ev.get("ts", 0)) / 1000)
		var detail := str(ev.get("detail", ""))
		if detail.length() > 21:
			detail = detail.substr(0, 20) + "…"
		(
			lines
			. append(
				(
					"[color=%s]%03d  %s  %-13s  %d  %04d  %d[/color]"
					% [
						color,
						int(ev.get("seq", 0)),
						hhmmss,
						label,
						int(ev.get("level", 0)) + 1,
						int(ev.get("score", 0)),
						int(ev.get("hearts", 0)),
					]
				)
			)
		)
		if detail != "" and event_name in ["door_locked", "run_finished", "run_abandoned"]:
			lines.append("      [color=#9aa0b5]%s[/color]" % detail)
	_table.text = "\n".join(lines)


func _color_for(event_name: String) -> String:
	match event_name:
		"damage", "player_down":
			return "#e5484d"
		"coin_collected", "key_collected", "game_won", "run_finished":
			return "#f2c14e"
		"level_completed", "level_loaded":
			return "#7fd1ae"
		"session_start", "run_started":
			return "#9fd0ff"
		_:
			return "#f4f1e6"


func _short_path(path: String) -> String:
	if path.begins_with("user://"):
		return path
	return path


func _draw() -> void:
	draw_rect(Rect2(0, 0, 640, 360), UiKit.BG)
	draw_rect(Rect2(16, 70, 608, 236), Color("0d0f16"))
	draw_rect(Rect2(16, 70, 608, 236), Color("2f3547"), false, 1.0)
	draw_rect(Rect2(16, 307, 608, 1), Color("2f3547"))
