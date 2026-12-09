# M3 — Trazabilidad y auditoría

**Estado:** ✅ Liberado en `v1.0.0` · **PR:** #6 (`feature/actividad-3-liberacion`)
**Código:** `scripts/audit_log.gd` (autoload), `scripts/audit_viewer.gd`,
`scenes/audit.tscn`, `tools/audit_db.py`
**Datos:** `docs/auditoria/logs/*.jsonl`, `docs/auditoria/auditoria.db`,
`docs/auditoria/visor.html`
**Pruebas:** 6 casos en `tests/e2e.gd`, `tests/audit_demo.gd`,
`python3 tools/audit_db.py --verify`

## 1. Objetivo

Que cada partida deje un rastro **íntegro y consultable**: qué pasó, cuándo, en
qué nivel, con qué puntaje y con cuántas vidas. El rastro debe poder verse desde
el juego y desde una base de datos SQLite con un visor HTML.

## 2. Historias de usuario

| ID | Historia | Prioridad |
|---|---|---|
| US-11 | Como desarrollador quiero una bitácora por sesión para depurar sin instrumentar el juego a mano. | Alta |
| US-12 | Como auditor quiero detectar si alguien alteró un evento. | Alta |
| US-13 | Como jugador quiero ver el registro de mi partida desde el menú. | Media |
| US-14 | Como equipo quiero cargar las bitácoras en una base de datos y consultarlas en un tablero. | Alta |

## 3. Criterios de aceptación

| ID | Dado / cuando / entonces | Verificación |
|---|---|---|
| AC-16 | Dado el arranque, cuando se inicia la sesión, entonces se crea `user://audit/session-*.jsonl` con `session_start`. | `tests/e2e.gd` «existe el archivo JSONL» |
| AC-17 | Dado un evento, cuando se registra, entonces incluye `seq, ts, session, event, level, score, hearts, detail, prev, hash`. | `scripts/audit_log.gd::_append` |
| AC-18 | Dado un evento, cuando se calcula su hash, entonces `hash = SHA256(seq|ts|session|event|level|score|hearts|detail|prev)`. | `tests/e2e.gd` «cadena válida» y `tools/audit_db.py --verify` |
| AC-19 | Dado un evento alterado, cuando se verifica la cadena, entonces la comprobación falla. | `tests/e2e.gd` «detecta un evento alterado» |
| AC-20 | Dado el menú, cuando se pulsa Registro, entonces se abre el visor con sesión, número de eventos y estado de la cadena. | `scenes/audit.tscn`, captura `06-auditoria.png` |
| AC-21 | Dados los JSONL, cuando se ejecuta `tools/audit_db.py`, entonces crea las tablas `sessions`, `events`, `artifacts`, `commits` y `checks`, y genera `visor.html`. | `docs/auditoria/auditoria.db`, `visor.html` |
| AC-22 | Dado el visor HTML, cuando se filtra por evento o texto, entonces la tabla se reduce sin recargar. | JS del visor |
| AC-23 | Dado el fixture `tests/audit_demo.gd`, cuando se ejecuta, entonces produce una sesión completa (moneda, llave, daño, nivel, victoria, fin) con cadena válida. | `tests/audit_demo.tscn` |

## 4. Modelo de datos

```sql
sessions(id, started_at, ended_at, events, coins, keys, damage, levels,
         final_score, won, chain_ok, source)
events(session, seq, ts, event, level, score, hearts, detail, prev, hash,
       PRIMARY KEY(session, seq))
artifacts(id, version, kind, file, sha256, bytes, recorded_at)
commits(sha, tag, subject, author, date)
checks(id, name, result, detail, recorded_at)
```

## 5. Requisitos no funcionales

| ID | Requisito |
|---|---|
| RNF-09 | La escritura es *append-only* y se hace `flush()` por evento para sobrevivir a un cierre abrupto. |
| RNF-10 | La verificación no necesita red ni servicios externos. |
| RNF-11 | El visor del juego funciona sin conexión y sin plugins (solo GDScript + JSON). |
| RNF-12 | El visor HTML es autocontenido (CSS y JS embebidos), sin CDN. |
| RNF-13 | La bitácora no guarda datos personales: solo eventos de juego. |

## 6. Plan y tareas

| ID | Tarea | Estado |
|---|---|---|
| T-14 | Autoload `AuditLog` con sesión, eventos y hash chain | ✅ |
| T-15 | Instrumentar `GameState`, `Game`, `Door`, menú, créditos y fin | ✅ |
| T-16 | Escena y script del visor de auditoría | ✅ |
| T-17 | Botón Registro en el menú | ✅ |
| T-18 | Importador SQLite + visor HTML + verificador | ✅ |
| T-19 | Fixture de sesión completa | ✅ |
| T-20 | 6 pruebas e2e de integridad | ✅ |

## 7. Riesgos y decisiones

- **Decisión:** no se usa SQLite dentro de Godot (requeriría un plugin nativo);
  el juego escribe JSONL y la herramienta de escritorio lo importa a SQLite.
  Así el APK sigue siendo pequeño y sin dependencias nativas extra.
- **Riesgo:** el archivo crece sin límite. **Mitigación:** una sesión = un
  archivo; el visor muestra los últimos 24 eventos y la DB pagina.
- **Riesgo:** hash chain mal implementada. **Mitigación:** la misma fórmula está
  en GDScript y Python, y se verifica en ambos lados.
- **Limitación:** la cadena detecta alteraciones, no las impide; para
  inmutabilidad real habría que firmar o enviar a un servidor.

## 8. Evidencia

- `docs/AUDITORIA.md` (modelo, consultas y comandos).
- `docs/auditoria/visor.html` (tablero).
- Captura `docs/screenshots/06-auditoria.png`.
- `python3 tools/audit_db.py --verify` → **cadena verificada**.
