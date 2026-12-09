# PR #6 — Actividad 3: liberación, SDD, auditoría y distribución

**Rama:** `feature/actividad-3-liberacion` → `main`
**Tipo:** feature + docs + release
**Cierra:** Actividad 3 (integración de las unidades 2 y 3)

## Resumen

- Libera la versión **v1.0.0**: APK firmado para Android y build web.
- Añade **trazabilidad y auditoría**: JSONL por sesión, cadena SHA-256, visor
  dentro del juego, SQLite y tablero HTML.
- Incorpora **módulos SDD M1–M4**, planeación ejecutada, análisis estático con
  gdtoolkit y pruebas de carga k6.
- Añade **empaque** (portada, banner, icono, ficha de tienda), créditos con foto,
  videos y documento formal.

## Cambios principales

| Área | Archivos |
|---|---|
| Versión y preset | `project.godot`, `export_presets.cfg` |
| Auditoría | `scripts/audit_log.gd`, `scripts/audit_viewer.gd`, `scenes/audit.tscn` |
| Instrumentación | `scripts/game_state.gd`, `game.gd`, `door.gd`, menú, créditos y fin |
| Herramientas | `tools/audit_db.py`, `tools/static_analysis.sh`, `tools/gd_metrics.py` |
| Carga | `tests/load/k6-web.js` |
| Pruebas | `tests/e2e.gd`, `tests/audit_demo.gd/.tscn` |
| Documentación | `docs/sdd/`, `docs/PLAN-ACT3.md`, `docs/AUDITORIA.md`, `docs/ANALISIS-ESTATICO.md`, `docs/PRUEBAS-CARGA.md`, `docs/RELEASE-v1.0.0.md`, `docs/PORTAFOLIO-ACT3.md` |
| Empaque | `docs/empaque/`, `docs/auditoria/visor.html`, `docs/auditoria/visor.png` |
| Videos | `docs/video/demo-v1.0.0.mp4`, `docs/video/equipo-v1.0.0.mp4` |

## Cómo probar

```bash
GODOT=/ruta/a/godot ./tools/test.sh          # 21/21
GDLINT=/ruta/a/gdlint GDFORMAT=/ruta/a/gdformat \
  PYTHON=python3 ./tools/static_analysis.sh   # 0 problemas
python3 tools/audit_db.py --verify            # cadena verificada
./tools/build_web.sh && ./tools/serve_web.sh &
k6 run tests/load/k6-web.js                   # 0 % errores
```

## Checklist

- [x] 21/21 pruebas e2e (6 de auditoría).
- [x] `gdlint` y `gdformat --check` limpios.
- [x] Cadena SHA-256 verificada en GDScript y Python.
- [x] APK `1.0.0` firmado (`versionCode 3`, minSdk 24).
- [x] Web exportada y probada con k6 (0 % errores).
- [x] README, manual y notas de release actualizados.
- [x] Capturas, videos y créditos con foto.
- [x] Documento formal y presentación generados.

## Capturas

| Menú | Créditos | Auditoría |
|---|---|---|
| `docs/screenshots/01-menu.png` | `docs/screenshots/05-creditos.png` | `docs/screenshots/06-auditoria.png` |

## Notas de revisión

- El equipo es de una persona: la revisión es propia y el merge se hace con
  `--no-ff` para conservar el historial.
- Los binarios (`build/*.apk`, `*.zip`) no se versionan; van como adjuntos de la
  Release `v1.0.0`.
