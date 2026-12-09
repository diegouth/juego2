# 🚀 Release `v1.0.0` — La Llave del Laberinto

**Fecha:** 9 de diciembre de 2026
**Tag:** [`v1.0.0`](https://github.com/diegouth/juego2/releases/tag/v1.0.0)
**Materia:** Desarrollo de Videojuegos — Actividad 3: Liberación y Distribución
**Integrante:** Diego Alejandro Franco Partida

---

## 1. Resumen

Primera versión **liberada y distribuible** del prototipo. Cierra el bucle
menú → dos niveles → fin, añade puntaje con récord, créditos con foto, bitácora
de auditoría con cadena SHA-256 y entrega **APK Android** + **build web**.

## 2. Artefactos

| Artefacto | Archivo | Tamaño | SHA-256 |
|---|---|---:|---|
| APK Android | `llave-del-laberinto-v1.0.0.apk` | 51 MB | `4faa35b1812ec12502eaa07476d3587ac5e8ab31e801b6a44f5357916e3e2ea5` |
| Versión web | `llave-del-laberinto-v1.0.0-web.zip` | 11 MB | `23084a670a7c988d8474de5699ab650a276977b751ceee081afcc2329cb2b514` |

- **Android:** 7.0+ (API 24), `arm64-v8a` / `x86_64`, firma de depuración v2/v3,
  paquete `com.equipo.llavedellaberinto`, `versionCode 3`.
- **Web:** descomprimir y servir con `./tools/serve_web.sh` (cabeceras
  `COOP`/`COEP`).

## 3. Cambios desde `v0.3-beta`

### 3.1 Distribución

- Versión `1.0.0` (`versionCode 3`) en `project.godot` y `export_presets.cfg`.
- APK firmado y build web exportada; instrucciones de instalación en el README.
- Servidor web de desarrollo con hilos (`ThreadingHTTPServer`) y cabeceras
  `COOP`/`COEP`.
- Empaque: portada 1280×720, banner 1024×500, icono 512×512 y ficha de tienda.

### 3.2 Trazabilidad y auditoría

- Autoload `AuditLog`: un JSONL por sesión, *append-only* y con `flush()` por
  evento.
- Cadena de hashes SHA-256 por evento (`prev` + payload).
- Instrumentación de `GameState`, `Game`, `Door`, menú, créditos y fin.
- Visor `Menú → Registro` con sesión, eventos y estado de la cadena.
- `tools/audit_db.py`: importación a SQLite (`sessions`, `events`, `artifacts`,
  `commits`, `checks`), verificación y tablero HTML autocontenido.
- Fixture `tests/audit_demo.tscn` con una sesión completa de 14 eventos.

### 3.3 Calidad

- Suite e2e ampliada de 15 a **21 comprobaciones** (6 de auditoría).
- `gdlint` y `gdformat --check` limpios; métricas propias en
  `docs/ANALISIS-ESTATICO.md`.
- Prueba de carga k6 de la web: 33 VUs, 3 582 checks, **0 % de errores**,
  p95 de assets 1,6 ms y p95 del WASM 81,45 ms (`docs/PRUEBAS-CARGA.md`).

### 3.4 Documentación y evidencias

- Specs SDD M1–M4 con criterios de aceptación y trazabilidad (`docs/sdd/`).
- Planeación ejecutada (`docs/PLAN-ACT3.md`), manual actualizado y README con
  capturas, videos y enlaces.
- Portafolio formal (`docs/Portafolio-Actividad-3.docx` y PDF) y presentación.
- Videos: general del equipo (2:23), partida completa (2:13) y clip individual
  (0:50).
- Créditos con **foto y nombre** del integrante.

## 4. Compatibilidad y requisitos

| Plataforma | Requisitos |
|---|---|
| Android | Android 7.0 (API 24)+, `arm64-v8a` o `x86_64`, ~60 MB libres |
| Web | Navegador con WebGL 2 y `SharedArrayBuffer` (Chrome/Firefox/Edge actuales) |
| PC desde código | Godot 4.7.x, 4 GB RAM |

## 5. Instalación rápida

```bash
# Android (USB)
adb install -r llave-del-laberinto-v1.0.0.apk

# Web
./tools/serve_web.sh     # http://localhost:8060/
```

## 6. Verificación

| Comprobación | Resultado |
|---|---|
| `./tools/test.sh` | 21/21 PASS |
| `gdlint` / `gdformat` | 0 problemas / 0 cambios |
| `audit_db.py --verify` | 4 sesiones, 43 eventos, cadena OK |
| k6 | 0 % errores, umbrales superados |
| `apksigner verify` | firma v2/v3 válida |
| `aapt2 dump badging` | `versionName 1.0.0`, `versionCode 3`, minSdk 24 |

## 7. Problemas conocidos

- **D-05:** el joystick táctil ignora arrastres que empiezan sobre la barra
  superior del HUD (mejora menor).
- **D-06:** un enemigo puede atascarse en una esquina (mejora menor).
- El APK usa clave de depuración; para Google Play se requiere un keystore de
  release.
- La cadena de auditoría detecta alteraciones, pero no las impide; no hay firma
  digital ni envío a servidor.

## 8. Créditos

Godot 4.7.2 (MIT) · fuente Press Start 2P (SIL OFL 1.1) · arte y audio propios
(CC0) · código MIT. Ver `LICENSE`, `assets/fonts/OFL.txt` y la pantalla de
créditos.

---

**Repositorio:** <https://github.com/diegouth/juego2>
**Release:** <https://github.com/diegouth/juego2/releases/tag/v1.0.0>
