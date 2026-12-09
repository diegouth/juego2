# Portafolio de evidencias
## Actividad 3 — Liberación y Distribución
### *La Llave del Laberinto* `v1.0.0`

![Portada](empaque/portada-1280x720.png)

| Campo | Valor |
|---|---|
| **Materia** | Desarrollo de Videojuegos |
| **Profesor** | Ivan Rogelio Chenoweth Chenoweth |
| **Integrante** | Diego Alejandro Franco Partida |
| **Matrícula / correo** | a23311024@uthermosillo.edu.mx |
| **Institución** | Universidad Tecnológica de Hermosillo |
| **Motor** | Godot Engine 4.7.2 · GDScript |
| **Entrega** | 9 de diciembre de 2026 |
| **Repositorio** | <https://github.com/diegouth/juego2> |
| **Release** | <https://github.com/diegouth/juego2/releases/tag/v1.0.0> |

---

## Índice

1. Resumen ejecutivo
2. Enlaces de entrega
3. Requisitos de la actividad y evidencia
4. Planeación ejecutada
5. El juego y su arquitectura
6. Módulos bajo el esquema SDD
7. Pull Requests y aportaciones del equipo
8. Análisis de código estático
9. Pruebas de carga con k6
10. Trazabilidad y auditoría en base de datos
11. Liberación y distribución
12. Cambios desde la última revisión
13. Evidencias audiovisuales
14. Pruebas y calidad
15. Limitaciones y trabajo futuro
16. Conclusiones
17. Anexos

---

## 1. Resumen ejecutivo

*La Llave del Laberinto* es un juego 2D de laberintos en vista cenital. El
jugador recorre dos niveles construidos con mapas ASCII, recoge monedas, evita
pinchos y enemigos, toma la llave y cruza la puerta. Tiene tres corazones, un
marcador de puntos y un récord persistente.

La Actividad 3 cierra el proyecto con una **versión liberada**: APK firmado para
Android, build web, tag `v1.0.0`, notas de release, videos, créditos con foto y
un portafolio formal. Además integra los entregables de las unidades 2 y 3:
**planeación ejecutada, módulos SDD con Pull Requests, análisis estático,
pruebas de carga k6 y visores de trazabilidad/auditoría sobre una base SQLite**.

Resultados principales:

| Indicador | Resultado |
|---|---|
| Pruebas e2e | **21/21 PASS** |
| `gdlint` / `gdformat` | **0 problemas / 0 cambios pendientes** |
| Carga web (k6) | 33 VUs · 3 582 checks · **0 % errores** |
| Auditoría | 4 sesiones · 43 eventos · **cadena SHA-256 verificada** |
| APK | 51 MB · firma v2/v3 · `versionName 1.0.0` |
| Web | 38 MB de runtime · p95 81,45 ms en loopback |

---

## 2. Enlaces de entrega

| Elemento | Enlace |
|---|---|
| Repositorio | <https://github.com/diegouth/juego2> |
| Release `v1.0.0` (APK + web) | <https://github.com/diegouth/juego2/releases/tag/v1.0.0> |
| APK Android | `releases/download/v1.0.0/llave-del-laberinto-v1.0.0.apk` |
| Versión web | `releases/download/v1.0.0/llave-del-laberinto-v1.0.0-web.zip` |
| PR #1 — núcleo jugable | <https://github.com/diegouth/juego2/pull/1> |
| PR #2 — créditos y release beta | <https://github.com/diegouth/juego2/pull/2> |
| PR #3 — video y reporte | <https://github.com/diegouth/juego2/pull/3> |
| PR #4 — README y enlaces | <https://github.com/diegouth/juego2/pull/4> |
| PR #5 — puntaje y monedas | <https://github.com/diegouth/juego2/pull/5> |
| PR #6 — Actividad 3 | <https://github.com/diegouth/juego2/pull/6> |
| Manual de usuario | [`MANUAL.md`](MANUAL.md) |
| Planeación | [`PLAN-ACT3.md`](PLAN-ACT3.md) |
| Specs SDD | [`sdd/`](sdd/) |
| Análisis estático | [`ANALISIS-ESTATICO.md`](ANALISIS-ESTATICO.md) |
| Pruebas de carga | [`PRUEBAS-CARGA.md`](PRUEBAS-CARGA.md) |
| Auditoría | [`AUDITORIA.md`](AUDITORIA.md) |
| Notas de release | [`RELEASE-v1.0.0.md`](RELEASE-v1.0.0.md) |
| Ficha de tienda | [`empaque/ficha-tienda.md`](empaque/ficha-tienda.md) |
| Este portafolio (DOCX) | [`Portafolio-Actividad-3.docx`](Portafolio-Actividad-3.docx) |
| Este portafolio (PDF) | [`Portafolio-Actividad-3.pdf`](Portafolio-Actividad-3.pdf) |
| Presentación (PPTX) | [`presentacion/Actividad-3.pptx`](presentacion/Actividad-3.pptx) |
| Presentación (PDF) | [`presentacion/Actividad-3.pdf`](presentacion/Actividad-3.pdf) |
| Video general del equipo | [`video/equipo-v1.0.0.mp4`](video/equipo-v1.0.0.mp4) |
| Partida completa | [`video/demo-v1.0.0.mp4`](video/demo-v1.0.0.mp4) |
| Clip individual | [`video/individual-diego.mp4`](video/individual-diego.mp4) |

---

## 3. Requisitos de la actividad y evidencia

### 3.1 Liberación y distribución

| Requisito | Dónde se cumple |
|---|---|
| Instrucciones de descarga e instalación | README, [`MANUAL.md`](MANUAL.md) y [`empaque/ficha-tienda.md`](empaque/ficha-tienda.md) |
| Aplicación en medio de almacenamiento | APK firmado `1.0.0` + ZIP web en `build/` y en la Release |
| Diseño de empaque | [`empaque/`](empaque/): portada, banner, icono, ficha y hoja de contacto |
| README con capturas relevantes | `README.md` con 6 capturas y 3 videos |
| Video de cada integrante jugando | [`video/individual-diego.mp4`](video/individual-diego.mp4) (con iniciales y nombre) |
| Release (tag) final y cambios | Tag `v1.0.0` + [`RELEASE-v1.0.0.md`](RELEASE-v1.0.0.md) |
| Video general del equipo con foto y nombres en créditos | [`video/equipo-v1.0.0.mp4`](video/equipo-v1.0.0.mp4) y captura `05-creditos.png` |

### 3.2 Integración de las unidades 2 y 3

| Requisito del profesor | Evidencia |
|---|---|
| Ejecutar la planeación establecida | [`PLAN-ACT3.md`](PLAN-ACT3.md) con fases F0–F9, WBS y riesgos |
| Módulos desarrollados bajo esquema SDD | [`sdd/`](sdd/) con M1–M4: spec, plan, tareas y evidencia |
| Pull Requests de cada integrante | PRs #1–#6, cada uno con descripción, pruebas y merge `--no-ff` |
| Análisis de código estático | [`ANALISIS-ESTATICO.md`](ANALISIS-ESTATICO.md), `docs/analisis/` |
| Pruebas de carga con K6 o JMeter | [`PRUEBAS-CARGA.md`](PRUEBAS-CARGA.md), `tests/load/k6-web.js` |
| Visores de trazabilidad y auditoría en la base de datos | [`AUDITORIA.md`](AUDITORIA.md), `docs/auditoria/visor.html` y visor en el juego |
| Documento formal consolidado | Este documento (DOCX/PDF) |
| Presentación o video con funcionalidad y aportaciones | `docs/presentacion/` + video general |

---

## 4. Planeación ejecutada

La planeación se organizó en diez fases con criterio de terminado (código
compila, pruebas verdes, lint limpio, spec y evidencia). El detalle está en
[`PLAN-ACT3.md`](PLAN-ACT3.md); este es el resumen:

| Fase | Entregable | Estado |
|---|---|---|
| F0 Definición | Alcance y criterios de la Actividad 3 | ✅ |
| F1 Núcleo jugable | Menú, niveles, llave, puerta, vidas y HUD | ✅ |
| F2 Créditos y release beta | Créditos, audio, e2e y APK `v0.2-alpha` | ✅ |
| F3 Video y reporte | Demo, capturas y reporte de Actividad 2 | ✅ |
| F4 Puntaje y manual | Monedas, récord, manual y pruebas de beta | ✅ |
| F5 SDD y análisis | Specs M1–M4, gdtoolkit y métricas | ✅ |
| F6 Auditoría | JSONL, SHA-256, visor, SQLite y tablero | ✅ |
| F7 Carga y empaque | k6, APK/web `v1.0.0`, portada y ficha | ✅ |
| F8 Liberación | Tag, notas, README y videos | ✅ |
| F9 Documento y presentación | Portafolio DOCX/PDF y PPTX/PDF | ✅ |

Riesgos principales y mitigación: falta de templates/SDK (verificación previa),
bot de grabación atascado (grabación con `--fixed-fps 30` y video de respaldo),
servidor de desarrollo sin concurrencia (`ThreadingHTTPServer`), y cadena de
auditoría implementada en dos lenguajes (misma fórmula y verificación cruzada).

---

## 5. El juego y su arquitectura

### 5.1 Bucle jugable

```
Menú → Jugar → Nivel 1 → llave → puerta → Nivel 2 → llave → puerta → ¡Escapaste!
         ↓                                     ↓
      Créditos/Registro                    Game Over → Reintentar / Menú
```

### 5.2 Componentes

| Componente | Responsabilidad |
|---|---|
| `GameState` (autoload) | Único punto de verdad: corazones, llave, nivel, puntaje, récord, audio y mapa de teclas |
| `AuditLog` (autoload) | Bitácora por sesión con cadena SHA-256 |
| `Game` (`Node2D`) | Lee el mapa ASCII, construye muros/objetos, monta la HUD y cambia de escena |
| `Player` (`CharacterBody2D`) | Movimiento en 8 direcciones, colisión, daño e invulnerabilidad |
| `Coin`, `KeyItem`, `Spike`, `Enemy` (`Area2D`) | Coleccionables y obstáculos; cada uno dibuja con `_draw` y reacciona a `body_entered` |
| `Door` (`Area2D`) | Cerrada sin llave; con llave pide el cambio de nivel |
| `Hud`, `UiKit` | Interfaz compartida: corazones, llave, nivel, marcador, avisos y joystick |
| `AuditViewer` (`Control`) | Visor de trazabilidad dentro del juego |
| `tools/audit_db.py` | Importa JSONL a SQLite, verifica la cadena y genera el tablero HTML |

### 5.3 Decisiones de diseño

- **Estado global con señales:** la moneda no conoce la HUD; emite
  `score_changed` y la HUD se redibuja. Ningún objeto de la escena modifica la
  interfaz directamente.
- **Mapas como texto:** `levels/*.txt` permite diseñar y probar niveles sin
  abrir el editor.
- **Cambio de escena diferido:** evita liberar cuerpos dentro de un callback de
  física.
- **Auditoría fuera del APK:** el juego escribe JSONL y la herramienta de
  escritorio importa a SQLite; así no se añade un plugin nativo ni se engorda
  el APK.

---

## 6. Módulos bajo el esquema SDD

Se usó **Spec-Driven Development**: primero la especificación con criterios de
aceptación verificables, después el plan/tareas, la implementación y la
evidencia. Cada spec vive en [`sdd/`](sdd/).

| Módulo | Objetivo | Criterios | Evidencia |
|---|---|---:|---|
| **M1 Núcleo jugable** | Menú, movimiento, llave, puerta, daño, vidas y fin | AC-01…AC-09 | 15 casos e2e, capturas 01–04 |
| **M2 Puntaje** | Monedas, marcador, récord y valores | AC-10…AC-15 | e2e, manual y CP-04/05/14 |
| **M3 Auditoría** | Bitácora íntegra, visor, SQLite y tablero | AC-16…AC-23 | 6 casos e2e, fixture, `audit_db --verify` |
| **M4 Distribución** | APK, web, release, carga y empaque | AC-24…AC-32 | APK, ZIP, k6 y ficha |

La trazabilidad spec → código → prueba está en
[`sdd/README.md`](sdd/README.md). Ejemplo de criterio:

> **AC-19.** Dado un evento alterado, cuando se verifica la cadena, entonces la
> comprobación falla. **Verificación:** `tests/e2e.gd` «la cadena detecta un
> evento alterado».

---

## 7. Pull Requests y aportaciones del equipo

El equipo es de una persona; aun así, cada aportación entró por una rama
`feature/...`, se revisó y se fusionó con `--no-ff` para conservar el historial.

| PR | Rama | Aportación | Pruebas |
|---|---|---|---|
| #1 | `feature/nucleo-jugable` | Menú, jugador, nivel 1, llave, puerta, pinchos, enemigos, vidas y HUD | e2e inicial |
| #2 | `feature/creditos-y-release` | Créditos, audio, e2e, export Android y README | 11/11 |
| #3 | `feature/video-y-reporte` | Video de demo, capturas y reporte | Capturas |
| #4 | `fix/readme-enlaces` | Enlaces de descarga y nombres | — |
| #5 | `feature/puntaje-y-monedas` | Monedas, puntaje, récord, manual y pruebas de beta | 15/15 |
| #6 | `feature/actividad-3-liberacion` | SDD, auditoría, análisis, k6, empaque y release `v1.0.0` | 21/21 |

| Integrante | Aportaciones | PRs |
|---|---|---|
| **Diego Alejandro Franco Partida** | Programación, niveles, arte, audio, puntaje, auditoría, análisis, carga, empaque, documentación y videos | #1–#6 |

> El PR #6 está descrito en [`pr/PR-6-actividad-3.md`](pr/PR-6-actividad-3.md)
> y se fusionó localmente con `--no-ff` (merge `a588172`); el entorno de
> generación no tenía credenciales para publicar en GitHub. Los pasos para
> publicar la rama, el tag y los adjuntos están en
> [`PUBLICAR-RELEASE.md`](PUBLICAR-RELEASE.md).

---

## 8. Análisis de código estático

**Herramientas:** gdtoolkit 4.5.0 (`gdlint`, `gdformat`) y un analizador propio
(`tools/gd_metrics.py`) que mide LOC, funciones, complejidad ciclomática
aproximada, anidamiento y deuda técnica. Reporte completo:
[`ANALISIS-ESTATICO.md`](ANALISIS-ESTATICO.md).

| Métrica | Valor |
|---|---:|
| Archivos GDScript | 19 |
| Líneas totales / de código | 1 941 / 1 517 |
| Funciones | 112 |
| Complejidad media | 2,7 |
| Complejidad máxima | 15 (`tests/demo.gd::_play`, herramienta) |
| Función más larga | 88 líneas (`tests/e2e.gd::_ready`, suite) |
| Líneas > 100 caracteres | 0 |
| `gdlint` | 0 problemas |
| `gdformat --check` | 19 archivos sin cambios |

Hallazgos y correcciones: se normalizaron 12 archivos con `gdformat`, se
eliminaron las 17 líneas largas iniciales, se añadieron 6 pruebas de integridad
y se corrigió el analizador para contar `static func`. Las funciones más
complejas están aisladas en el bot de grabación y la suite, no en el código de
producción.

---

## 9. Pruebas de carga con k6

**Herramienta:** Grafana k6 `v2.4.0`. **Escenario:** `tests/load/k6-web.js` con
dos perfiles: navegación concurrente (`assets`, 1→30 VUs) y descarga completa
del runtime WASM (3 VUs × 2). **Servidor:** `tools/serve_web.sh`
(`ThreadingHTTPServer`, localhost:8060). Reporte completo:
[`PRUEBAS-CARGA.md`](PRUEBAS-CARGA.md).

| Métrica | Valor | Umbral | Estado |
|---|---:|---:|---|
| Peticiones HTTP | 1 791 (89,1 req/s) | — | — |
| Comprobaciones | 3 582 | > 99 % | ✅ 100 % |
| Peticiones fallidas | 0,00 % | < 1 % | ✅ |
| p95 assets | 1,60 ms | < 500 ms | ✅ |
| p95 WASM (38 MB) | 81,45 ms | < 5 000 ms | ✅ |
| Datos recibidos | 681 MB (34 MB/s) | — | — |

Lectura: el cuello de botella es la descarga inicial del runtime (38 MB), no el
HTML/JS/PCK. En producción se recomienda CDN, compresión Brotli/gzip y caché
`immutable`; el servidor Python es solo para desarrollo local.

---

## 10. Trazabilidad y auditoría en base de datos

### 10.1 Bitácora y cadena de hashes

Cada partida escribe un JSONL en `user://audit/session-*.jsonl`. Cada evento
incluye `seq`, `ts`, `session`, `event`, `level`, `score`, `hearts`, `detail`,
`prev` y `hash`, con:

```
hash_i = SHA256(seq|ts|session|event|level|score|hearts|detail|prev)
prev_i = hash_{i-1};  prev_0 = 64 ceros
```

Si se altera o borra un evento, la cadena falla. La misma fórmula está en
GDScript y Python; se verificó con una prueba que modifica un evento y espera
`false`.

### 10.2 Visor dentro del juego

`Menú → Registro` muestra la sesión, el número de eventos, el estado
`VERIFICADA/ALTERADA` y la tabla de eventos con hora, nivel, puntos y vidas.

![Visor de auditoría](screenshots/06-auditoria.png)

### 10.3 Base SQLite y tablero HTML

`tools/audit_db.py` importa los JSONL a SQLite y genera un tablero
autocontenido. Tablas: `sessions`, `events`, `artifacts`, `commits`, `checks`.
Resultado actual: **4 sesiones, 43 eventos, 4/4 cadenas OK**.

![Tablero de auditoría](auditoria/visor-doc.png)

Consultas de ejemplo (detalle en [`AUDITORIA.md`](AUDITORIA.md)):

```sql
SELECT id, events, coins, keys, damage, final_score,
       CASE chain_ok WHEN 1 THEN 'OK' ELSE 'ALTERADA' END AS cadena
FROM sessions ORDER BY started_at DESC;

SELECT seq, datetime(ts/1000, 'unixepoch') AS hora, event, level, score, hearts
FROM events WHERE session = '20261209-115831-9546' ORDER BY seq;
```

---

## 11. Liberación y distribución

### 11.1 Artefactos

| Artefacto | Archivo | Tamaño | SHA-256 |
|---|---|---:|---|
| APK Android | `llave-del-laberinto-v1.0.0.apk` | 51 MB | `4faa35b1…6e3e2ea5` |
| Versión web | `llave-del-laberinto-v1.0.0-web.zip` | 11 MB | `23084a67…cb2b514` |

- **APK:** paquete `com.equipo.llavedellaberinto`, `versionCode 3`,
  `versionName 1.0.0`, `minSdk 24`, `arm64-v8a`/`x86_64`, firma v2/v3 de
  depuración, sin permisos.
- **Web:** `index.html`, `index.js`, `index.wasm` (38 MB) e `index.pck`; servidor
  con `COOP`/`COEP`.

### 11.2 Instalación

**Android:** descargar el APK, permitir “origen desconocido”, instalar y abrir.
También `adb install -r`. **Web:** descomprimir y ejecutar
`./tools/serve_web.sh`, abrir <http://localhost:8060/>.

### 11.3 Empaque

| Pieza | Archivo |
|---|---|
| Portada 1280×720 | [`empaque/portada-1280x720.png`](empaque/portada-1280x720.png) |
| Banner 1024×500 | [`empaque/banner-1024x500.png`](empaque/banner-1024x500.png) |
| Icono 512×512 | [`empaque/icono-512.png`](empaque/icono-512.png) |
| Hoja de capturas | [`empaque/capturas-contacto.png`](empaque/capturas-contacto.png) |
| Ficha de tienda | [`empaque/ficha-tienda.md`](empaque/ficha-tienda.md) |

---

## 12. Cambios desde la última revisión (`v0.3-beta`)

| Área | Cambios |
|---|---|
| Distribución | Versión 1.0.0, APK firmado, web, servidor con hilos, empaque |
| Auditoría | JSONL, SHA-256, visor en el juego, SQLite y tablero HTML |
| Calidad | 21/21 e2e, gdlint/gdformat limpios, métricas, k6 |
| Documentación | Specs SDD, planeación, manual, release notes, README |
| Evidencias | Créditos con foto, video general, partida completa y clip individual |
| Equipo | Reparto de aportaciones y PRs #1–#6 |

El detalle está en [`RELEASE-v1.0.0.md`](RELEASE-v1.0.0.md).

---

## 13. Evidencias audiovisuales

| Evidencia | Archivo | Duración |
|---|---|---:|
| Video general del equipo (portada, créditos con foto, partida, cierre) | [`video/equipo-v1.0.0.mp4`](video/equipo-v1.0.0.mp4) | 2:23 |
| Partida completa (menú → créditos → nivel 1 → nivel 2 → fin) | [`video/demo-v1.0.0.mp4`](video/demo-v1.0.0.mp4) | 2:13 |
| Clip individual del integrante (iniciales DAfP) | [`video/individual-diego.mp4`](video/individual-diego.mp4) | 0:50 |

Capturas: menú, nivel 1, nivel 2, Game Over, créditos con foto y visor de
auditoría en `docs/screenshots/`. La hoja de contacto está en
[`empaque/capturas-contacto.png`](empaque/capturas-contacto.png).

---

## 14. Pruebas y calidad

| Prueba | Comando | Resultado |
|---|---|---|
| e2e de mecánicas y auditoría | `./tools/test.sh` | **21/21 PASS** |
| Formato | `gdformat --check scripts tests` | 19 archivos sin cambios |
| Lint | `gdlint scripts tests` | 0 problemas |
| Integridad de auditoría | `python3 tools/audit_db.py --verify` | 4/4 cadenas OK |
| Carga web | `k6 run tests/load/k6-web.js` | 0 % errores, umbrales OK |
| Firma APK | `apksigner verify` | v2/v3 válida |
| Metadatos APK | `aapt2 dump badging` | `1.0.0` / code 3 / API 24 |
| Alcanzabilidad de mapas | BFS | 10/10 objetos por nivel |

Casos manuales y defectos conocidos en [`PRUEBAS-BETA.md`](PRUEBAS-BETA.md):
D-05 (joystick sobre la barra superior) y D-06 (enemigo atascado en esquina)
siguen abiertos como mejoras menores.

---

## 15. Limitaciones y trabajo futuro

- Dos niveles; el diseño de niveles adicionales queda como siguiente iteración.
- Sin guardado de partida a medias (solo el récord).
- La auditoría es local y detecta alteraciones, pero no las impide; para
  inmutabilidad real se requiere firma digital o envío a un servidor.
- El APK usa clave de depuración; para Google Play hace falta un keystore de
  release y una ficha de tienda definitiva.
- La versión web descarga 38 MB en el primer arranque; se mitiga con CDN y
  compresión.
- Mejoras: tercer nivel con proyectiles, récord por tiempo, multijugador local
  y localización al inglés.

---

## 16. Conclusiones

El proyecto cumple el ciclo completo de un videojuego: concepción, prototipo,
beta y **liberación**. La versión `v1.0.0` es instalable (APK) y ejecutable en
navegador (web), con instrucciones, empaque, capturas, videos y créditos con
foto.

La integración de las unidades 2 y 3 quedó demostrada con evidencia
verificable: **planeación ejecutada**, **módulos SDD con PRs**, **análisis
estático limpio**, **pruebas de carga con k6** y **trazabilidad/auditoría en
SQLite con visores**. Las 21 pruebas automáticas, la cadena SHA-256 y los
umbrales de carga dan una base sólida para la siguiente iteración.

---

## 17. Anexos

### 17.1 Comandos de reproducción

```bash
# Jugar desde el código
godot --path .

# Pruebas funcionales (21)
GODOT=/ruta/a/godot ./tools/test.sh

# Análisis estático
GDLINT=/ruta/a/gdlint GDFORMAT=/ruta/a/gdformat \
  PYTHON=python3 ./tools/static_analysis.sh

# Auditoría
python3 tools/audit_db.py --verify
python3 tools/audit_db.py
xdg-open docs/auditoria/visor.html

# Carga web
./tools/build_web.sh
./tools/serve_web.sh &
k6 run tests/load/k6-web.js

# Build Android
export JAVA_HOME=/ruta/al/jdk17
./tools/build_apk.sh
```

### 17.2 Estructura

```
scenes/     menú, juego, fin, créditos, auditoría
scripts/    lógica, UI, estado y bitácora
levels/     mapas ASCII
tests/      e2e, fixture de auditoría, capturas, bot y k6
tools/      build, serve, test, análisis, auditoría, videos y reportes
docs/       sdd, auditoria, analisis, pruebas-carga, empaque, screenshots, video
```

### 17.3 Créditos y licencias

- **Motor:** Godot Engine 4.7.2 — MIT.
- **Tipografía:** Press Start 2P — SIL OFL 1.1.
- **Gráficos:** dibujados con `CanvasItem` — CC0 1.0.
- **Música y efectos:** sintetizados con `tools/gen_audio.py` — CC0 1.0.
- **Código:** MIT.

La misma información, con **foto y nombre**, está en *Menú → Créditos*.
