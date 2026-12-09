# M1 — Núcleo jugable

**Estado:** ✅ Liberado en `v1.0.0` · **PR:** #1 (`feature/nucleo-jugable`)
**Código:** `scenes/main_menu.tscn`, `scenes/game.tscn`, `scenes/end_screen.tscn`,
`scripts/game.gd`, `player.gd`, `door.gd`, `key_item.gd`, `spike.gd`,
`enemy.gd`, `hud.gd`, `game_state.gd`, `ui_kit.gd`
**Pruebas:** `tests/e2e.gd` (CP-01 a CP-15), `docs/PRUEBAS-BETA.md`

## 1. Objetivo

Tener un bucle jugable completo y cerrado: menú → nivel → llave → puerta →
siguiente nivel → fin de partida → menú. El jugador debe poder perder y
reintentar sin reiniciar la aplicación.

## 2. Historias de usuario

| ID | Historia | Prioridad |
|---|---|---|
| US-01 | Como jugador quiero un menú con Jugar, Créditos y Salir para empezar o consultar la autoría. | Alta |
| US-02 | Como jugador quiero moverme en 8 direcciones con teclado o dedo y no atravesar muros. | Alta |
| US-03 | Como jugador quiero recoger una llave y abrir una puerta para avanzar de nivel. | Alta |
| US-04 | Como jugador quiero perder un corazón al tocar pinchos o enemigos y reaparecer al inicio. | Alta |
| US-05 | Como jugador quiero ver Game Over y poder reintentar desde el nivel 1. | Alta |
| US-06 | Como jugador quiero ver mis corazones, la llave y el nivel en la HUD. | Media |

## 3. Criterios de aceptación

| ID | Dado / cuando / entonces | Verificación |
|---|---|---|
| AC-01 | Dado el arranque, cuando se abre la escena principal, entonces aparece el menú con Jugar, Créditos, Registro y Salir. | `tests/shots.gd` (01-menu), CP-01 |
| AC-02 | Dado el nivel 1, cuando el jugador toca un muro, entonces se detiene y no lo atraviesa. | `player.gd`, CP-03 |
| AC-03 | Dado el nivel 1, cuando el jugador toca la llave, entonces `has_key = true` y la puerta se dibuja abierta. | `tests/e2e.gd` «tocar la llave la recoge» |
| AC-04 | Dado el nivel 1 con llave, cuando el jugador toca la puerta, entonces avanza al nivel 2 y la llave se consume. | `tests/e2e.gd` «la puerta con llave avanza» |
| AC-05 | Dado el nivel 1 sin llave, cuando el jugador toca la puerta, entonces no avanza y ve «¡NECESITAS LA LLAVE!». | `door.gd`, CP-11 |
| AC-06 | Dado 3 corazones, cuando el jugador pisa un pincho, entonces pierde 1 corazón, reaparece al inicio y queda invulnerable 1,2 s. | `tests/e2e.gd` «el pincho quita un corazón» y «reaparece» |
| AC-07 | Dado 0 corazones, cuando termina la animación de daño, entonces se abre Game Over con Reintentar y Menú. | `end_screen.gd`, CP-09 |
| AC-08 | Dado Game Over, cuando se pulsa Reintentar, entonces vuelve al nivel 1 con 3 corazones y 0 puntos. | `end_screen.gd`, CP-13 |
| AC-09 | Dado el nivel 2, cuando se cruza la última puerta, entonces aparece «¡ESCAPASTE!». | `game.gd::complete_level`, CP-12 |

## 4. Requisitos no funcionales

| ID | Requisito |
|---|---|
| RNF-01 | 60 FPS en escritorio y 30-45 FPS en emulador Android. |
| RNF-02 | Los mapas se cargan desde `levels/*.txt` sin recompilar escenas. |
| RNF-03 | Los muros se agrupan por tramos para no crear un cuerpo por celda. |
| RNF-04 | El cambio de escena se difiere para no liberar cuerpos dentro de un callback de física. |

## 5. Plan y tareas

| ID | Tarea | Estado |
|---|---|---|
| T-01 | Menú principal con 4 botones y pie de versión | ✅ |
| T-02 | Jugador `CharacterBody2D` con movimiento en 8 direcciones e invulnerabilidad | ✅ |
| T-03 | Carga del mapa ASCII y construcción de muros, pinchos, llave y puerta | ✅ |
| T-04 | Enemigo que patrulla y rebota en muros | ✅ |
| T-05 | HUD con corazones, llave, nivel y avisos | ✅ |
| T-06 | Pantalla de fin con Reintentar / Menú | ✅ |
| T-07 | Pruebas e2e de las mecánicas | ✅ |

## 6. Riesgos y decisiones

- **Riesgo:** el jugador podía quedar atrapado en un muro al reaparecer.
  **Mitigación:** el punto de reaparición es la celda `P` del mapa, siempre
  transitable; verificado con BFS.
- **Riesgo:** errores de física al cambiar de escena desde `body_entered`.
  **Mitigación:** `call_deferred` en `complete_level()`.
- **Decisión:** el estado global vive en `GameState` (autoload); las escenas no
  se comunican directamente entre sí.

## 7. Evidencia

- Pruebas: `GODOT=... ./tools/test.sh` → 21/21 (15 de este módulo).
- Capturas: `docs/screenshots/01-menu.png` a `04-game-over.png`.
- Video: `docs/video/demo-v1.0.0.mp4`.
