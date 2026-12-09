# Métricas de código GDScript

Generado por `tools/gd_metrics.py` · 2026-12-09 19:04 UTC

## Resumen

| Métrica | Valor |
|---|---|
| Archivos analizados | 19 |
| Líneas totales | 1941 |
| Líneas de código (sin blancos ni comentarios) | 1517 |
| Funciones | 112 |
| Complejidad ciclomática media (aprox.) | 2.7 |
| Complejidad máxima | 15 (`_play` en `tests/demo.gd`) |
| Función más larga | 88 líneas (`_ready` en `tests/e2e.gd`) |

> La complejidad es una aproximación: cuenta `if/elif/for/while/match/and/or`
> sobre el cuerpo de cada función y suma 1 (complejidad base). No mide
> complejidad cognitiva ni de datos.

## Por archivo

| Archivo | LOC | Código | Funciones | Cx media | Cx máx | Función más larga | Líneas >100 | Indent. máx |
|---|---:|---:|---:|---:|---|---:|---:|---:|
| `scripts/audit_log.gd` | 195 | 155 | 12 | 2.8 | 6 (`session_files`) | 27 (`_payload`) | 0 | 3 |
| `scripts/audit_viewer.gd` | 183 | 157 | 5 | 3.6 | 12 (`_refresh`) | 64 (`_refresh`) | 0 | 6 |
| `scripts/coin.gd` | 47 | 33 | 4 | 1.5 | 3 (`_on_body_entered`) | 12 (`_ready`) | 0 | 2 |
| `scripts/credits.gd` | 118 | 94 | 2 | 1.0 | 1 (`_ready`) | 79 (`_ready`) | 0 | 2 |
| `scripts/door.gd` | 57 | 44 | 4 | 3.5 | 7 (`_on_body_entered`) | 17 (`_draw`) | 0 | 3 |
| `scripts/end_screen.gd` | 85 | 71 | 2 | 4.0 | 6 (`_ready`) | 71 (`_ready`) | 0 | 3 |
| `scripts/enemy.gd` | 56 | 44 | 4 | 3.0 | 6 (`_is_wall`) | 13 (`_physics_process`) | 0 | 3 |
| `scripts/game.gd` | 208 | 157 | 15 | 2.6 | 8 (`_build_level`) | 42 (`_build_level`) | 0 | 5 |
| `scripts/game_state.gd` | 171 | 123 | 16 | 2.0 | 5 (`_setup_audio`) | 19 (`_setup_audio`) | 0 | 3 |
| `scripts/hud.gd` | 96 | 75 | 5 | 2.8 | 6 (`_draw`) | 34 (`_ready`) | 0 | 3 |
| `scripts/key_item.gd` | 39 | 28 | 4 | 1.5 | 3 (`_on_body_entered`) | 12 (`_ready`) | 0 | 2 |
| `scripts/main_menu.gd` | 87 | 66 | 4 | 1.8 | 3 (`_draw`) | 63 (`_ready`) | 0 | 2 |
| `scripts/player.gd` | 69 | 53 | 4 | 3.0 | 4 (`_physics_process`) | 14 (`_physics_process`) | 0 | 2 |
| `scripts/spike.gd` | 37 | 29 | 3 | 1.7 | 2 (`_on_body_entered`) | 13 (`_ready`) | 0 | 4 |
| `scripts/ui_kit.gd` | 79 | 64 | 5 | 1.2 | 2 (`draw_heart`) | 17 (`button`) | 0 | 3 |
| `tests/audit_demo.gd` | 36 | 28 | 1 | 4.0 | 4 (`_ready`) | 30 (`_ready`) | 0 | 4 |
| `tests/demo.gd` | 146 | 123 | 8 | 5.6 | 15 (`_play`) | 39 (`_play`) | 0 | 4 |
| `tests/e2e.gd` | 133 | 101 | 7 | 2.9 | 5 (`_ready`) | 88 (`_ready`) | 0 | 3 |
| `tests/shots.gd` | 99 | 72 | 7 | 2.9 | 7 (`_ready`) | 33 (`_ready`) | 0 | 3 |

## Top de funciones por complejidad

| Archivo | Función | Línea | Líneas | Cx |
|---|---|---:|---:|---:|
| `tests/demo.gd` | `_play` | 44 | 39 | 15 |
| `tests/demo.gd` | `_bfs` | 120 | 27 | 13 |
| `scripts/audit_viewer.gd` | `_refresh` | 95 | 64 | 12 |
| `scripts/game.gd` | `_build_level` | 54 | 42 | 8 |
| `tests/shots.gd` | `_ready` | 10 | 33 | 7 |
| `scripts/door.gd` | `_on_body_entered` | 29 | 12 | 7 |
| `scripts/end_screen.gd` | `_ready` | 6 | 71 | 6 |
| `scripts/hud.gd` | `_draw` | 70 | 27 | 6 |
| `tests/shots.gd` | `_game_shot` | 71 | 24 | 6 |
| `tests/demo.gd` | `_recompute` | 83 | 21 | 6 |
| `scripts/audit_log.gd` | `session_files` | 157 | 16 | 6 |
| `scripts/audit_log.gd` | `read_events` | 181 | 15 | 6 |

## Deuda técnica detectada

- `tests/audit_demo.gd`: 2 llamada(s) a `print` (revisar si son de depuración).
- `tests/e2e.gd`: 3 llamada(s) a `print` (revisar si son de depuración).
- `tests/shots.gd`: 2 llamada(s) a `print` (revisar si son de depuración).
