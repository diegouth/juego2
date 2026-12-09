extends Node
## Fixture de trazabilidad: recorre todos los tipos de evento de la bitácora
## (moneda, llave, daño, nivel, victoria y fin) sin abrir ventana.
## Uso: godot --headless --path . res://tests/audit_demo.tscn


func _ready() -> void:
	GameState.reset_run()
	await get_tree().process_frame

	for i in 3:
		GameState.collect_coin(10)
	GameState.collect_key()
	GameState.damage(1)
	GameState.advance_level()
	AuditLog.log_event("level_loaded", "nivel 2")

	GameState.collect_coin(10)
	GameState.collect_key()
	GameState.won = true
	AuditLog.log_event("game_won", "ultima puerta cruzada")
	GameState.commit_record()
	AuditLog.log_event("end_screen_shown", "victoria=true")

	var ok := AuditLog.verify_chain()
	print(
		(
			"== AUDIT FIXTURE: %d eventos · cadena %s =="
			% [
				AuditLog.events.size(),
				"OK" if ok else "ALTERADA",
			]
		)
	)
	print("archivo: %s" % AuditLog.log_path)
	get_tree().quit(0 if ok else 1)
