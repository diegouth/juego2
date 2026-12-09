# 🧩 Módulos bajo el esquema SDD (Spec-Driven Development)

**Proyecto:** *La Llave del Laberinto* `v1.0.0`
**Integrante:** Diego Alejandro Franco Partida

---

## 1. Qué significa SDD aquí

SDD (desarrollo guiado por especificación) invierte el orden habitual:
primero se escribe **qué** debe cumplir un módulo y **cómo se va a comprobar**;
después se implementa y se verifica. Cada módulo tiene cuatro artefactos:

| Artefacto | Contenido |
|---|---|
| **Spec** | Objetivo, historias de usuario, criterios de aceptación y requisitos no funcionales |
| **Plan** | Decisiones de diseño, archivos que se tocan y riesgos |
| **Tasks** | Lista ejecutable de tareas con su estado |
| **Evidence** | Pruebas, capturas, PR y ruta del código que cumple cada criterio |

La especificación es la fuente de verdad: si el código y la spec discrepan, se
corrige el código o se actualiza la spec **con justificación**, nunca se deja la
ambigüedad.

## 2. Flujo de trabajo

```
idea → spec.md → revisión → plan/tasks → rama feature/* → implementación
     → pruebas (e2e / estáticas / carga) → Pull Request → merge --no-ff → release
```

Cada rama `feature/...` implementa una spec y termina en un **Pull Request**
con: resumen, criterios cubiertos, pruebas ejecutadas y capturas. El merge usa
`--no-ff` para conservar el punto de integración.

## 3. Módulos de esta entrega

| ID | Módulo | Spec | Estado | PR |
|---|---|---|---|---|
| M1 | Núcleo jugable (menú, movimiento, llave, puerta, daño, vidas) | [`M1-nucleo-jugable.spec.md`](M1-nucleo-jugable.spec.md) | ✅ Liberado | #1 |
| M2 | Puntaje, monedas y récord | [`M2-puntaje.spec.md`](M2-puntaje.spec.md) | ✅ Liberado | #5 |
| M3 | Trazabilidad y auditoría (JSONL + SHA-256 + SQLite + visores) | [`M3-auditoria.spec.md`](M3-auditoria.spec.md) | ✅ Liberado | #6 |
| M4 | Liberación y distribución (APK + web + release + carga) | [`M4-distribucion.spec.md`](M4-distribucion.spec.md) | ✅ Liberado | #6 |

## 4. Convenciones de una spec

- **US-xx**: historia de usuario.
- **AC-xx**: criterio de aceptación verificable (dado / cuando / entonces).
- **RNF-xx**: requisito no funcional (rendimiento, seguridad, mantenibilidad).
- **T-xx**: tarea del plan.
- Cada AC apunta a un archivo, una prueba o un artefacto concreto.

## 5. Trazabilidad spec → código → prueba

| Spec | Código principal | Prueba / evidencia |
|---|---|---|
| M1 | `scripts/game.gd`, `player.gd`, `door.gd`, `spike.gd`, `enemy.gd` | `tests/e2e.gd` (CP 1-15), `docs/PRUEBAS-BETA.md` |
| M2 | `scripts/coin.gd`, `game_state.gd`, `hud.gd`, `end_screen.gd` | `tests/e2e.gd` (moneda, llave, nivel), `docs/MANUAL.md` |
| M3 | `scripts/audit_log.gd`, `audit_viewer.gd`, `scenes/audit.tscn`, `tools/audit_db.py` | `tests/e2e.gd` (6 casos), `tests/audit_demo.gd`, `docs/AUDITORIA.md`, `docs/auditoria/visor.html` |
| M4 | `export_presets.cfg`, `tools/build_apk.sh`, `build_web.sh`, `serve_web.sh`, `README.md` | APK firmado, web exportada, `docs/PRUEBAS-CARGA.md`, Release `v1.0.0` |
