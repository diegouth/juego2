extends Node
## Autoload "AuditLog": bitácora de trazabilidad de la sesión.
##
## Cada evento se guarda como una línea JSON en `user://audit/session-*.jsonl`
## y lleva una cadena de hashes SHA-256 (hash anterior + payload). Así, si se
## altera o elimina un evento, la cadena deja de verificar. El visor del juego
## (`scenes/audit.tscn`) y `tools/audit_db.py` comprueban esa cadena y la
## cargan en SQLite para el tablero de auditoría.

const VERSION := "1.0.0"
const DIR := "user://audit"
const GENESIS := "0000000000000000000000000000000000000000000000000000000000000000"
const MAX_MEMORY := 300

var session_id := ""
var log_path := ""
var events: Array[Dictionary] = []
var enabled := true

var _seq := 0
var _prev := GENESIS
var _file: FileAccess


func _ready() -> void:
	if not enabled:
		return
	DirAccess.make_dir_recursive_absolute(ProjectSettings.globalize_path(DIR))
	session_id = _new_session_id()
	log_path = "%s/session-%s.jsonl" % [DIR, session_id]
	_file = FileAccess.open(log_path, FileAccess.WRITE)
	if _file == null:
		push_warning("AuditLog: no se pudo crear %s" % log_path)
	log_event("session_start", "version %s" % VERSION)


func _new_session_id() -> String:
	var stamp := Time.get_datetime_string_from_system().replace("-", "").replace(":", "").replace(
		"T", "-"
	)
	return "%s-%04d" % [stamp, randi() % 10000]


## Registra un evento con el estado actual de la partida.
func log_event(event_name: String, detail := "") -> void:
	if not enabled:
		return
	var level := 0
	var score := 0
	var hearts := 0
	var game_state := get_node_or_null("/root/GameState")
	if game_state != null:
		level = int(game_state.get("level_index"))
		score = int(game_state.get("score"))
		hearts = int(game_state.get("hearts"))
	_append(level, score, hearts, event_name, detail)


func _append(level: int, score: int, hearts: int, event_name: String, detail: String) -> void:
	var ts := int(Time.get_unix_time_from_system() * 1000.0)
	var payload := _payload(_seq, ts, session_id, event_name, level, score, hearts, detail, _prev)
	var hash := _sha256(payload)
	var event := {
		"seq": _seq,
		"ts": ts,
		"session": session_id,
		"event": event_name,
		"level": level,
		"score": score,
		"hearts": hearts,
		"detail": detail,
		"prev": _prev,
		"hash": hash,
	}
	events.append(event)
	if events.size() > MAX_MEMORY:
		events.pop_front()
	_seq += 1
	_prev = hash
	if _file != null:
		_file.store_line(JSON.stringify(event))
		_file.flush()


func _payload(
	seq: int,
	ts: int,
	session: String,
	event_name: String,
	level: int,
	score: int,
	hearts: int,
	detail: String,
	prev: String
) -> String:
	return (
		"%d|%d|%s|%s|%d|%d|%d|%s|%s"
		% [
			seq,
			ts,
			session,
			event_name,
			level,
			score,
			hearts,
			detail,
			prev,
		]
	)


func _sha256(text: String) -> String:
	var ctx := HashingContext.new()
	ctx.start(HashingContext.HASH_SHA256)
	ctx.update(text.to_utf8_buffer())
	return ctx.finish().hex_encode()


## Devuelve true si la cadena completa de la sesión es válida.
func verify_chain() -> bool:
	return verify_events(events)


## Verifica una lista de eventos que empiece en el hash génesis.
func verify_events(list: Array) -> bool:
	var prev := GENESIS
	for raw in list:
		if not (raw is Dictionary):
			return false
		var ev: Dictionary = raw
		if str(ev.get("prev", "")) != prev:
			return false
		var payload := _payload(
			int(ev.get("seq", 0)),
			int(ev.get("ts", 0)),
			str(ev.get("session", "")),
			str(ev.get("event", "")),
			int(ev.get("level", 0)),
			int(ev.get("score", 0)),
			int(ev.get("hearts", 0)),
			str(ev.get("detail", "")),
			prev
		)
		if _sha256(payload) != str(ev.get("hash", "")):
			return false
		prev = str(ev.get("hash", ""))
	return true


func recent(limit := 40) -> Array[Dictionary]:
	if events.size() <= limit:
		return events.duplicate()
	return events.slice(events.size() - limit)


## Archivos de sesión ordenados del más antiguo al más reciente.
func session_files() -> Array[String]:
	var names: Array[String] = []
	var dir := DirAccess.open(DIR)
	if dir == null:
		return names
	for name in dir.get_files():
		if name.begins_with("session-") and name.ends_with(".jsonl"):
			names.append(name)
	names.sort()
	var paths: Array[String] = []
	for name in names:
		paths.append("%s/%s" % [DIR, name])
	return paths


## Archivo de sesión más reciente, útil para el visor y las capturas.
func latest_log_path() -> String:
	var paths := session_files()
	if paths.is_empty():
		return ""
	return paths[paths.size() - 1]


## Lee un archivo de sesión y devuelve todos sus eventos.
func read_events(path: String) -> Array[Dictionary]:
	var list: Array[Dictionary] = []
	if path.is_empty():
		return list
	var file := FileAccess.open(path, FileAccess.READ)
	if file == null:
		return list
	while not file.eof_reached():
		var line := file.get_line().strip_edges()
		if line.is_empty():
			continue
		var parsed: Variant = JSON.parse_string(line)
		if parsed is Dictionary:
			list.append(parsed)
	return list
