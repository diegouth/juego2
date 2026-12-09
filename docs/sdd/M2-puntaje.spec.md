# M2 — Puntaje, monedas y récord

**Estado:** ✅ Liberado en `v1.0.0` · **PR:** #5 (`feature/puntaje-y-monedas`)
**Código:** `scripts/coin.gd`, `game_state.gd` (`collect_coin`, `commit_record`),
`hud.gd`, `end_screen.gd`, `levels/level_1.txt`, `levels/level_2.txt`
**Pruebas:** `tests/e2e.gd` (moneda, llave, nivel), `docs/MANUAL.md`

## 1. Objetivo

Dar una razón para explorar el laberinto y comparar partidas: monedas que
suman puntos, un marcador visible y un récord que sobrevive al cierre de la
aplicación.

## 2. Historias de usuario

| ID | Historia | Prioridad |
|---|---|---|
| US-07 | Como jugador quiero recoger monedas para sumar puntos. | Alta |
| US-08 | Como jugador quiero ver el marcador en todo momento. | Alta |
| US-09 | Como jugador quiero que mi mejor puntaje se guarde y aparezca en el menú y en el fin. | Media |
| US-10 | Como jugador quiero saber cuánto vale cada acción. | Media |

## 3. Criterios de aceptación

| ID | Dado / cuando / entonces | Verificación |
|---|---|---|
| AC-10 | Dada una moneda, cuando el jugador la toca, entonces desaparece y suma 10 puntos. | `tests/e2e.gd` «la moneda suma 10» y «desaparece» |
| AC-11 | Dada la llave, cuando se recoge, entonces suma 50 puntos. | `tests/e2e.gd` «la llave suma 50» |
| AC-12 | Dada la puerta con llave, cuando se cruza, entonces suma 100 puntos. | `tests/e2e.gd` «avanza al nivel 2» + `advance_level()` |
| AC-13 | Dado el HUD, cuando cambia el puntaje, entonces el marcador se actualiza por señal, sin que la moneda conozca el HUD. | `GameState.score_changed`, `hud.gd::_on_score_changed` |
| AC-14 | Dado un fin de partida, cuando el puntaje supera el récord, entonces se guarda en `user://record.cfg` y se muestra «NUEVO RECORD». | `GameState.commit_record`, CP-14 |
| AC-15 | Dado el menú, cuando hay récord guardado, entonces aparece `RECORD nnnn`. | `main_menu.gd` |

## 4. Requisitos no funcionales

| ID | Requisito |
|---|---|
| RNF-05 | El puntaje nunca es negativo (`maxi(score + points, 0)`). |
| RNF-06 | El récord se guarda en `user://record.cfg` (sin permisos especiales). |
| RNF-07 | Una partida completa de los dos niveles vale 460 puntos (8 monedas × 10 + 2 llaves × 50 + 2 puertas × 100). |
| RNF-08 | Las 8 monedas de cada nivel son alcanzables (verificado con BFS). |

## 5. Plan y tareas

| ID | Tarea | Estado |
|---|---|---|
| T-08 | Moneda `Area2D` con giro y recogida | ✅ |
| T-09 | `collect_coin`, `add_score`, `score_changed` | ✅ |
| T-10 | Marcador en HUD y puntaje final | ✅ |
| T-11 | Récord persistente y visualización | ✅ |
| T-12 | Colocar 8 monedas alcanzables por nivel | ✅ |
| T-13 | Pruebas de moneda y llave | ✅ |

## 6. Riesgos y decisiones

- **Decisión:** una moneda solo suma puntos; no abre puertas ni cambia vidas.
  La llave sigue siendo el único requisito para la puerta.
- **Riesgo:** doble recogida por dos callbacks en el mismo frame.
  **Mitigación:** bandera `collected` y `set_deferred("monitoring", false)`.
- **Riesgo:** récord corrupto. **Mitigación:** `ConfigFile` devuelve 0 si no
  existe o no se puede leer.

## 7. Evidencia

- `docs/MANUAL.md` (tabla de puntaje).
- `docs/PRUEBAS-BETA.md` (CP-04, CP-05, CP-06, CP-14).
- Captura `docs/screenshots/02-nivel-1.png` (marcador `PUNTOS 0000`).
