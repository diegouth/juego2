# 🔑 La Llave del Laberinto — `v1.0.0`

[![Release v1.0.0](https://img.shields.io/badge/release-v1.0.0-f2c14e)](https://github.com/diegouth/juego2/releases/tag/v1.0.0)
[![Descargar APK](https://img.shields.io/badge/descargar-APK%20Android-brightgreen)](https://github.com/diegouth/juego2/releases/download/v1.0.0/llave-del-laberinto-v1.0.0.apk)
[![Versión web](https://img.shields.io/badge/descargar-versi%C3%B3n%20web-blue)](https://github.com/diegouth/juego2/releases/download/v1.0.0/llave-del-laberinto-v1.0.0-web.zip)
[![Pruebas](https://img.shields.io/badge/pruebas-21%2F21-success)](docs/PRUEBAS-BETA.md)
[![Licencia](https://img.shields.io/badge/licencia-MIT-informational)](LICENSE)

Juego 2D de laberintos en vista cenital hecho con **Godot 4**. Recorres dos
niveles, esquivas pinchos y enemigos, recoges monedas y buscas la llave para
cruzar la puerta. Tienes **3 corazones** y un récord que se guarda en el
dispositivo. Esta es la **entrega final de la Actividad 3: Liberación y
Distribución**.

![Portada](docs/empaque/portada-1280x720.png)

| Menú | Nivel 1 |
|---|---|
| ![Menú principal](docs/screenshots/01-menu.png) | ![Nivel 1](docs/screenshots/02-nivel-1.png) |

| Nivel 2 | Game Over |
|---|---|
| ![Nivel 2](docs/screenshots/03-nivel-2.png) | ![Game Over](docs/screenshots/04-game-over.png) |

| Créditos con foto | Visor de auditoría |
|---|---|
| ![Créditos](docs/screenshots/05-creditos.png) | ![Auditoría](docs/screenshots/06-auditoria.png) |

---

## ⬇️ Descargar, instalar y jugar

### Android (formato principal)

1. Descarga **`llave-del-laberinto-v1.0.0.apk`** desde la
   [Release `v1.0.0`](https://github.com/diegouth/juego2/releases/tag/v1.0.0).
2. Abre el archivo en el teléfono. Android pedirá permitir **“Instalar apps de
   origen desconocido”** para el navegador o el gestor de archivos (es normal:
   el APK está firmado con una clave de depuración, no viene de Play Store).
3. Toca **Instalar** y abre **Llave del Laberinto**.
4. Requisitos: **Android 7.0 o superior (API 24+)**, arquitectura
   `arm64-v8a` (cualquier teléfono moderno) o `x86_64` (emulador), ~60 MB
   libres. No pide permisos ni conexión.

```bash
# Alternativa con el teléfono conectado por USB y depuración activada
adb install -r build/llave-del-laberinto-v1.0.0.apk
```

### Versión web (sin instalar nada)

1. Descarga **`llave-del-laberinto-v1.0.0-web.zip`** desde la Release y
   descomprímelo.
2. Sírvelo con cabeceras `COOP`/`COEP` (el runtime de Godot usa hilos y
   `SharedArrayBuffer`):

```bash
./tools/serve_web.sh      # http://localhost:8060/
```

También puedes subir la carpeta a itch.io como proyecto HTML. No abras
`index.html` con doble clic: el navegador bloqueará `SharedArrayBuffer`.

### PC, desde el código

```bash
git clone https://github.com/diegouth/juego2.git
cd juego2
godot --path .            # Godot 4.7.x (o abre project.godot en el editor)
```

---

## 🕹️ Controles y reglas

| Acción | Teclado | Táctil (Android) |
|---|---|---|
| Mover | Flechas o `WASD` | Arrastra el dedo en cualquier parte (joystick virtual) |
| Recoger llave / abrir puerta | Automático al tocarlos | Automático al tocarlos |
| Volver al menú | `Esc` | — |

- La puerta permanece **cerrada** hasta recoger la llave del nivel.
- **Pinchos** y **enemigos** quitan un corazón, te devuelven al inicio y dan
  1,2 s de invulnerabilidad.
- Con **0 corazones** termina la partida (*Game Over*).

### Puntaje

| Acción | Puntos |
|---|---:|
| Recoger una moneda | +10 |
| Recoger la llave | +50 |
| Cruzar la puerta | +100 |

Una partida completa de los dos niveles vale **460 puntos**. El récord se
guarda en `user://record.cfg` y aparece en el menú y en la pantalla de fin.

---

## 🆕 Novedades de `v1.0.0` (desde `v0.3-beta`)

- **Liberación y distribución:** APK firmado `1.0.0` (`versionCode 3`) y build
  web con instrucciones de instalación.
- **Créditos con foto y nombre** del integrante, versión y licencias.
- **Trazabilidad y auditoría:** bitácora JSONL con cadena de hashes SHA-256,
  visor dentro del juego (`Menú → Registro`), base SQLite y tablero HTML.
- **Análisis estático:** `gdlint`/`gdformat` limpios y métricas propias
  (`docs/ANALISIS-ESTATICO.md`).
- **Pruebas de carga:** escenario k6 para la web (`docs/PRUEBAS-CARGA.md`).
- **Suite e2e ampliada:** 21 comprobaciones (antes 15), incluidas las de
  integridad de la bitácora.
- **Empaque:** portada, banner, icono 512×512 y ficha de tienda
  (`docs/empaque/`).
- **Módulos SDD:** specs M1–M4 con criterios de aceptación y trazabilidad
  (`docs/sdd/`).

Detalle completo en [`docs/RELEASE-v1.0.0.md`](docs/RELEASE-v1.0.0.md).

---

## 🧾 Trazabilidad y auditoría

Cada partida deja una sesión en `user://audit/session-*.jsonl`. Cada evento
lleva `seq`, hora, nivel, puntos, vidas, `prev` y `hash`:

```
hash_i = SHA256(seq|ts|session|event|level|score|hearts|detail|prev)
```

Si alguien altera o borra un evento, la cadena deja de verificar. El visor del
juego lo muestra, y la herramienta de escritorio lo comprueba e importa a
SQLite:

```bash
python3 tools/audit_db.py --verify   # cadena verificada
python3 tools/audit_db.py            # SQLite + visor HTML
xdg-open docs/auditoria/visor.html
```

| Artefacto | Ruta |
|---|---|
| Visor en el juego | `scenes/audit.tscn` (Menú → Registro) |
| Logs de sesión | `docs/auditoria/logs/*.jsonl` |
| Base SQLite | `docs/auditoria/auditoria.db` |
| Tablero HTML | `docs/auditoria/visor.html` |
| Documentación | [`docs/AUDITORIA.md`](docs/AUDITORIA.md) |

![Tablero de auditoría](docs/auditoria/visor-doc.png)

---

## 🧩 Módulos bajo SDD y Pull Requests

El proyecto se desarrolló con **Spec-Driven Development**: cada módulo tiene
spec, plan, tareas y evidencia. Ver [`docs/sdd/`](docs/sdd/).

| Módulo | Spec | Código | Evidencia |
|---|---|---|---|
| M1 Núcleo jugable | [`M1`](docs/sdd/M1-nucleo-jugable.spec.md) | `game.gd`, `player.gd`, `door.gd`… | 15 casos e2e |
| M2 Puntaje y récord | [`M2`](docs/sdd/M2-puntaje.spec.md) | `coin.gd`, `game_state.gd`, `hud.gd` | e2e + manual |
| M3 Auditoría | [`M3`](docs/sdd/M3-auditoria.spec.md) | `audit_log.gd`, `audit_viewer.gd`, `audit_db.py` | 6 casos e2e + SQLite |
| M4 Distribución | [`M4`](docs/sdd/M4-distribucion.spec.md) | `export_presets.cfg`, `tools/*.sh` | APK + web + k6 |

| PR | Rama | Contenido |
|---|---|---|
| [PR #1](../../pull/1) | `feature/nucleo-jugable` | Menú, jugador, nivel 1, llave, puerta, pinchos, enemigos, vidas y HUD |
| [PR #2](../../pull/2) | `feature/creditos-y-release` | Créditos, audio, pruebas e2e, export Android y README |
| [PR #3](../../pull/3) | `feature/video-y-reporte` | Video de demostración y reporte |
| [PR #4](../../pull/4) | `fix/readme-enlaces` | Enlaces de descarga y nombres del equipo |
| [PR #5](../../pull/5) | `feature/puntaje-y-monedas` | Monedas, puntaje, récord, manual y pruebas de beta |
| [PR #6](../../pull/6) | `feature/actividad-3-liberacion` | SDD, auditoría, análisis estático, k6, empaque y release `v1.0.0` |

> Equipo de una persona: cada integrante abre su rama `feature/...`, la revisa
> y la fusiona a `main` con `--no-ff` para conservar el historial.
>
> El **PR #6** se preparó en [`docs/pr/PR-6-actividad-3.md`](docs/pr/PR-6-actividad-3.md)
> y se fusionó localmente con `--no-ff` (merge `a588172`) porque el entorno de
> generación no tenía credenciales para publicar en GitHub. Para publicar el
> repositorio, la rama, el tag y los adjuntos, sigue
> [`docs/PUBLICAR-RELEASE.md`](docs/PUBLICAR-RELEASE.md).

---

## 🧪 Calidad

```bash
GODOT=/ruta/a/godot ./tools/test.sh          # 21/21 comprobaciones e2e
GDLINT=/ruta/a/gdlint GDFORMAT=/ruta/a/gdformat \
  ./tools/static_analysis.sh                 # lint + formato + métricas
k6 run tests/load/k6-web.js                  # carga de la versión web
```

| Prueba | Resultado | Reporte |
|---|---|---|
| e2e de mecánicas + auditoría | **21/21 PASS** | [`docs/PRUEBAS-BETA.md`](docs/PRUEBAS-BETA.md) |
| `gdlint` / `gdformat` | 0 problemas / 0 cambios pendientes | [`docs/ANALISIS-ESTATICO.md`](docs/ANALISIS-ESTATICO.md) |
| Carga web (k6) | 33 VUs · 0 % errores · p95 assets 1,6 ms | [`docs/PRUEBAS-CARGA.md`](docs/PRUEBAS-CARGA.md) |
| Integridad de auditoría | 4 sesiones · 43 eventos · cadena OK | [`docs/AUDITORIA.md`](docs/AUDITORIA.md) |
| Firma del APK | v2/v3 válida, `versionName 1.0.0` | `apksigner verify` |

---

## 🛠️ Compilar el APK y la web

Requisitos: **Godot 4.7.x** con *export templates*, **JDK 17** y **Android SDK**
(`build-tools`, `platforms;android-35`, `platform-tools`).

```bash
export JAVA_HOME=/ruta/al/jdk17
./tools/build_apk.sh                 # build/llave-del-laberinto-v1.0.0.apk
./tools/build_web.sh                 # build/web/
cd build/web && zip -r ../llave-del-laberinto-v1.0.0-web.zip .
```

En Godot: *Editor → Ajustes del editor → Exportar → Android* (`Android SDK
Path`, `Java SDK Path`, `Debug Keystore`) y luego *Proyecto → Exportar*.

---

## 🎬 Evidencias audiovisuales

| Evidencia | Archivo | Duración |
|---|---|---:|
| Video general del equipo (portada + créditos con foto + partida + cierre) | [`docs/video/equipo-v1.0.0.mp4`](docs/video/equipo-v1.0.0.mp4) | 2:23 |
| Partida completa (menú → créditos → nivel 1 → nivel 2 → fin) | [`docs/video/demo-v1.0.0.mp4`](docs/video/demo-v1.0.0.mp4) | 2:13 |
| Clip individual del integrante jugando (con iniciales) | [`docs/video/individual-diego.mp4`](docs/video/individual-diego.mp4) | 0:50 |

Los videos se graban con `tools/record_video.sh` y se componen con
`tools/make_team_video.sh`.

---

## 🗂️ Estructura del repositorio

```
project.godot            Configuración (versión 1.0.0, autoloads AuditLog/GameState)
export_presets.cfg       Presets Android (1.0.0) y Web
scenes/                  Menú, juego, fin, créditos y auditoría
scripts/
  audit_log.gd           Bitácora JSONL + cadena SHA-256 (autoload)
  audit_viewer.gd        Visor de trazabilidad en el juego
  game_state.gd          Estado, puntaje, vidas, récord, entrada y audio
  game.gd                Nivel ASCII, HUD y cambio de escena
  player.gd / door.gd / key_item.gd / coin.gd / spike.gd / enemy.gd
  hud.gd / ui_kit.gd / main_menu.gd / end_screen.gd / credits.gd
levels/                  Mapas ASCII (level_1.txt, level_2.txt)
assets/                  Fuente OFL, audio, foto del integrante
tests/                   e2e, fixture de auditoría, capturas, bot y k6
tools/                   build, serve, test, análisis, auditoría, videos, reportes
docs/
  sdd/                   Specs M1–M4
  auditoria/             JSONL, SQLite, visor HTML y captura
  analisis/              gdlint, gdformat y métricas
  pruebas-carga/         Salida y resumen de k6
  empaque/               Portada, banner, icono y ficha de tienda
  screenshots/           Capturas del README
  video/                 Videos de evidencia
  MANUAL.md              Manual de usuario
  AUDITORIA.md           Modelo y consultas de auditoría
  ANALISIS-ESTATICO.md   Reporte de análisis estático
  PRUEBAS-CARGA.md       Reporte de k6
  PLAN-ACT3.md           Planeación ejecutada
  PORTAFOLIO-ACT3.md     Documento formal consolidado
  Portafolio-Actividad-3.docx/.pdf  Portafolio formal
  presentacion/          Presentación PPTX/PDF de 16 diapositivas
  RELEASE-v1.0.0.md      Notas de la release
  NOTAS-v1.0.0.md        Cuerpo para la Release de GitHub
  PUBLICAR-RELEASE.md    Pasos para publicar el tag y los adjuntos
```

---

## 👥 Equipo y créditos

| Integrante | Rol | PRs |
|---|---|---|
| **Diego Alejandro Franco Partida** | Programación, diseño de niveles, arte, audio, auditoría, pruebas y documentación | #1–#6 |

La misma información, con **foto y nombre**, aparece en *Menú → Créditos*.
Ver también [`docs/empaque/ficha-tienda.md`](docs/empaque/ficha-tienda.md).

### Licencias

- **Motor:** [Godot Engine 4.7.2](https://godotengine.org) — MIT.
- **Tipografía:** “Press Start 2P” — SIL OFL 1.1
  ([`assets/fonts/OFL.txt`](assets/fonts/OFL.txt)).
- **Gráficos:** dibujados por código con `CanvasItem` (`_draw`) — CC0 1.0.
- **Música y efectos:** sintetizados con `tools/gen_audio.py` — CC0 1.0.
- **Código:** MIT ([`LICENSE`](LICENSE)).
