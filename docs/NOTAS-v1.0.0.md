## La Llave del Laberinto — v1.0.0

Primera versión liberada del prototipo: dos laberintos, llave y puerta, pinchos,
enemigos, monedas con puntaje, 3 corazones, récord persistente, créditos con
foto y visor de auditoría con cadena SHA-256.

### Adjuntos
- `llave-del-laberinto-v1.0.0.apk` — Android 7.0+ (API 24), arm64-v8a / x86_64,
  firma de depuración. Instalar permitiendo "origen desconocido".
- `llave-del-laberinto-v1.0.0-web.zip` — descomprimir y servir con
  `./tools/serve_web.sh` (cabeceras COOP/COEP) o subir a itch.io.

### Novedades desde v0.3-beta
- Versión 1.0.0 y empaque (portada, banner, icono y ficha de tienda).
- Auditoría: JSONL por sesión, cadena SHA-256, visor en el juego, SQLite y
  tablero HTML.
- 21/21 pruebas e2e (6 nuevas de integridad).
- Análisis estático con gdtoolkit y pruebas de carga k6 (0 % errores).
- Specs SDD M1–M4, planeación ejecutada, documento formal y presentación.
- Créditos con foto y nombre; videos general e individual.

### Controles
WASD / flechas; en táctil, arrastra desde cualquier punto para el joystick.
`Esc` vuelve al menú. Menú → Registro abre la auditoría.

### Créditos
Godot 4.7.2 (MIT) · fuente Press Start 2P (OFL 1.1) · arte y audio propios
(CC0) · código MIT.
