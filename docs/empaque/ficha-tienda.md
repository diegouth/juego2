# 🎁 Ficha de empaque y publicación — *La Llave del Laberinto* `v1.0.0`

Esta ficha reúne los datos que pide una tienda (Google Play, itch.io) o un
repositorio de releases. Los artefactos viven en `build/` y en la Release
`v1.0.0` de GitHub.

## 1. Identidad

| Campo | Valor |
|---|---|
| Nombre | **La Llave del Laberinto** |
| Versión | `1.0.0` (`versionCode 3`) |
| Paquete Android | `com.equipo.llavedellaberinto` |
| Categoría | Juego · Laberintos / Arcade 2D |
| Precio | Gratuito, sin anuncios ni compras |
| Idiomas | Español (interfaz y documentación) |
| Público | Todo público |
| Motor | Godot Engine 4.7.2 (MIT) |
| Autoría | Diego Alejandro Franco Partida · UT Hermosillo |
| Año | 2026 |

## 2. Descripción corta (80 caracteres)

> Recoge la llave, esquiva pinchos y enemigos y cruza la puerta del laberinto.

## 3. Descripción larga

> *La Llave del Laberinto* es un juego 2D de laberintos en vista cenital.
> Recorres dos niveles construidos con mapas ASCII, esquivas pinchos y enemigos
> que patrullan, recoges monedas y buscas la llave para abrir la puerta.
> Tienes tres corazones: cada golpe te devuelve al inicio con un segundo de
> invulnerabilidad. El marcador suma 10 puntos por moneda, 50 por la llave y
> 100 por cruzar la puerta; el récord se guarda en el dispositivo.
>
> Incluye controles de teclado (flechas/WASD) y joystick táctil, música y
> efectos sintetizados, pantalla de créditos con la foto del equipo y un visor
> de auditoría que muestra la trazabilidad de cada partida.

## 4. Requisitos

| Plataforma | Requisitos |
|---|---|
| Android | **Android 7.0 (API 24)** o superior · `arm64-v8a` o `x86_64` · ~60 MB libres |
| Web | Navegador con WebGL 2 y `SharedArrayBuffer` (Chrome, Firefox, Edge actuales) |
| PC desde código | Godot 4.7.x · 4 GB RAM |

> El APK está firmado con la **clave de depuración** de Android. Para publicar
> en Google Play hay que generar un keystore de release y firmar con él.

## 5. Artefactos

| Artefacto | Ruta | Tamaño | SHA-256 |
|---|---|---:|---|
| APK Android | `build/llave-del-laberinto-v1.0.0.apk` | 51 MB | `4faa35b1…6e3e2ea5` |
| Versión web | `build/llave-del-laberinto-v1.0.0-web.zip` | 11 MB | `23084a67…cb2b514` |
| Portada | `docs/empaque/portada-1280x720.png` | 22 KB | — |
| Banner | `docs/empaque/banner-1024x500.png` | 85 KB | — |
| Icono | `docs/empaque/icono-512.png` | 5,9 KB | — |
| Hoja de contacto | `docs/empaque/capturas-contacto.png` | 69 KB | — |

## 6. Capturas para la tienda

| Orden | Archivo | Texto sugerido |
|---|---|---|
| 1 | `docs/screenshots/01-menu.png` | Menú principal |
| 2 | `docs/screenshots/02-nivel-1.png` | Nivel 1: llave, monedas y pinchos |
| 3 | `docs/screenshots/03-nivel-2.png` | Nivel 2: enemigos y puerta |
| 4 | `docs/screenshots/04-game-over.png` | Fin de partida y récord |
| 5 | `docs/screenshots/05-creditos.png` | Créditos con foto del equipo |
| 6 | `docs/screenshots/06-auditoria.png` | Visor de trazabilidad |

## 7. Privacidad y permisos

- **No** solicita permisos de Android (el APK no declara `uses-permission`).
- **No** recoge datos personales ni se conecta a un servidor.
- El récord (`user://record.cfg`) y la bitácora de auditoría
  (`user://audit/session-*.jsonl`) se guardan **solo en el dispositivo**.
- El usuario puede borrar esos datos desinstalando la app o limpiando su
  almacenamiento.

## 8. Instrucciones de instalación (Android)

1. Descarga el APK desde la Release `v1.0.0`.
2. Abre el archivo; si Android lo pide, activa **“Instalar apps de origen
   desconocido”** para el navegador o el gestor de archivos.
3. Toca **Instalar** y abre **Llave del Laberinto**.
4. Opcional por USB: `adb install -r build/llave-del-laberinto-v1.0.0.apk`.

## 9. Publicación en itch.io (versión web)

1. Descomprime `llave-del-laberinto-v1.0.0-web.zip`.
2. En itch.io crea un proyecto **HTML** y sube el contenido de la carpeta
   (no el ZIP directamente si la plataforma lo pide descomprimido).
3. Configura el embed a **960 × 540** y activa *SharedArrayBuffer* si itch.io lo
   ofrece; si no, sirve la carpeta con `tools/serve_web.sh` o un servidor con
   cabeceras `COOP: same-origin` y `COEP: require-corp`.
