# M4 — Liberación y distribución

**Estado:** ✅ Liberado en `v1.0.0` · **PR:** #6 (`feature/actividad-3-liberacion`)
**Código/build:** `export_presets.cfg`, `tools/build_apk.sh`, `tools/build_web.sh`,
`tools/serve_web.sh`, `tools/record_video.sh`, `tools/make_team_video.sh`
**Artefactos:** `build/llave-del-laberinto-v1.0.0.apk`,
`build/llave-del-laberinto-v1.0.0-web.zip`
**Pruebas:** `docs/PRUEBAS-CARGA.md` (k6), `tools/test.sh`, `apksigner verify`

## 1. Objetivo

Entregar el juego en un medio de almacenamiento instalable y reproducible:
APK firmado para Android y build web para navegador, con instrucciones,
capturas, videos, notas de release y un tag de versión.

## 2. Historias de usuario

| ID | Historia | Prioridad |
|---|---|---|
| US-15 | Como profesor quiero descargar e instalar el juego sin compilar. | Alta |
| US-16 | Como jugador sin Android quiero probarlo en el navegador. | Alta |
| US-17 | Como equipo quiero un release con notas de cambios y tag. | Alta |
| US-18 | Como equipo quiero saber que la web aguanta una clase concurrente. | Media |

## 3. Criterios de aceptación

| ID | Dado / cuando / entonces | Verificación |
|---|---|---|
| AC-24 | Dado el repo, cuando se ejecuta `./tools/build_apk.sh`, entonces produce un APK firmado con `versionName 1.0.0` y `versionCode 3`. | `aapt2 dump badging`, `apksigner verify` |
| AC-25 | Dado el APK, cuando se instala en Android 7.0+, entonces abre el menú sin pantalla en blanco. | CP-19 |
| AC-26 | Dado el repo, cuando se ejecuta `./tools/build_web.sh`, entonces exporta `build/web/` con `index.wasm` y `index.pck`. | `build/web/` |
| AC-27 | Dado `build/web/`, cuando se sirve con `tools/serve_web.sh`, entonces incluye `COOP`/`COEP` y el juego carga. | `tools/serve_web.sh` |
| AC-28 | Dada la web servida, cuando se ejecuta k6, entonces `http_req_failed < 1 %` y p95 assets < 500 ms. | `docs/PRUEBAS-CARGA.md` |
| AC-29 | Dado el README, cuando se abre, entonces tiene instrucciones de instalación, capturas, videos y enlaces al release. | `README.md` |
| AC-30 | Dado el repositorio, cuando se consulta el tag, entonces existe `v1.0.0` con notas de cambios desde `v0.3-beta`. | `git tag`, `docs/RELEASE-v1.0.0.md` |
| AC-31 | Dado el APK y la web, cuando se calcula su SHA-256, entonces coincide con la ficha de empaque. | `docs/empaque/ficha-tienda.md` |
| AC-32 | Dado el video general, cuando se reproduce, entonces muestra el menú, los créditos con foto y una partida. | `docs/video/equipo-v1.0.0.mp4` |

## 4. Requisitos no funcionales

| ID | Requisito |
|---|---|
| RNF-14 | El APK no pide permisos y funciona sin conexión. |
| RNF-15 | La build web usa `gl_compatibility` y `thread_support=true`. |
| RNF-16 | Los binarios no se versionan en Git; van como adjuntos de la Release. |
| RNF-17 | El build es reproducible con Godot 4.7.2, JDK 17 y Android SDK 35. |

## 5. Plan y tareas

| ID | Tarea | Estado |
|---|---|---|
| T-21 | Bump de versión a `1.0.0` en proyecto y preset | ✅ |
| T-22 | Compilar y firmar APK | ✅ |
| T-23 | Exportar y comprimir la web | ✅ |
| T-24 | Servidor local con hilos y cabeceras COOP/COEP | ✅ |
| T-25 | Escenario k6 y reporte de carga | ✅ |
| T-26 | Portada, banner, icono y ficha de tienda | ✅ |
| T-27 | README, manual, notas de release y tag | ✅ |
| T-28 | Video general con créditos y video individual | ✅ |

## 6. Riesgos y decisiones

- **Riesgo:** el APK de depuración no sirve para Play Store.
  **Mitigación:** se documenta; para producción se genera un keystore de release.
- **Riesgo:** el primer arranque web descarga 38 MB.
  **Mitigación:** caché, compresión y CDN en producción; medido con k6.
- **Decisión:** se entrega APK + web, no solo código, para que el profesor
  pueda jugar sin instalar Godot.

## 7. Evidencia

- `build/llave-del-laberinto-v1.0.0.apk` (51 MB, firma válida).
- `build/llave-del-laberinto-v1.0.0-web.zip` (11 MB).
- `docs/empaque/` (portada, banner, icono, ficha).
- `docs/PRUEBAS-CARGA.md` (k6).
- `docs/video/equipo-v1.0.0.mp4` y `docs/video/individual-diego.mp4`.
