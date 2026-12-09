# ⚡ Pruebas de carga de la versión web — `v1.0.0`

**Proyecto:** *La Llave del Laberinto* · **Herramienta:** Grafana k6 `v2.4.0`
**Integrante:** Diego Alejandro Franco Partida · **Fecha:** 9 de diciembre de 2026
**Objetivo:** medir la entrega del paquete web (HTML, JS, PCK y runtime WASM)
bajo concurrencia y verificar que la distribución soporta una sesión de clase.

---

## 1. Escenario

La versión web se sirve con `tools/serve_web.sh`, un servidor HTTP de desarrollo
con las cabeceras `COOP`/`COEP` que exige Godot 4 (usa hilos y
`SharedArrayBuffer`). El script k6 `tests/load/k6-web.js` define dos escenarios:

| Escenario | Ejecutor | Carga | Qué mide |
|---|---|---|---|
| `assets` | `ramping-vus` | 1 → 10 → 30 → 0 VUs en 20 s | Navegación concurrente: `/`, `/index.js` y `/index.pck` |
| `wasm` | `per-vu-iterations` | 3 VUs × 2 iteraciones | Descarga completa del runtime de 38 MB (`/index.wasm`) |

Umbrales de aceptación:

```js
http_req_failed: rate < 1 %
http_req_duration{scenario:assets}: p(95) < 500 ms
http_req_duration{scenario:wasm}:   p(95) < 5 000 ms
checks: rate > 99 %
```

## 2. Ambiente

| Elemento | Detalle |
|---|---|
| Equipo | PC de escritorio, AMD Ryzen (8 hilos), 15 GB RAM |
| Sistema | Arch Linux, kernel 7.3.7-zen1 |
| Servidor | `tools/serve_web.sh` (`ThreadingHTTPServer`, localhost:8060) |
| Red | Loopback (sin latencia WAN) |
| Build | `build/web/` exportado con Godot 4.7.2 (`index.wasm` 38 MB, `index.pck` 424 KB) |
| k6 | `v2.4.0 (go1.26.11, linux/amd64)` |

## 3. Comando

```bash
./tools/build_web.sh
./tools/serve_web.sh &                  # http://127.0.0.1:8060
k6 run --summary-export=docs/pruebas-carga/k6-summary.json \
       tests/load/k6-web.js
```

## 4. Resultados

| Métrica | Valor | Umbral | Estado |
|---|---:|---:|---|
| Duración | 20,1 s | — | — |
| VUs máximas | 33 | — | — |
| Iteraciones | 601 | — | — |
| Peticiones HTTP | 1 791 (89,1 req/s) | — | — |
| Comprobaciones | 3 582 | > 99 % | ✅ 100 % |
| Peticiones fallidas | 0 (0,00 %) | < 1 % | ✅ |
| p(95) assets | **1,60 ms** | < 500 ms | ✅ |
| p(95) wasm | **81,45 ms** | < 5 000 ms | ✅ |
| p(95) total | 1,61 ms | — | — |
| Datos recibidos | 681 MB (34 MB/s) | — | — |

Salida textual completa: [`pruebas-carga/k6-salida.txt`](pruebas-carga/k6-salida.txt).
Resumen JSON: [`pruebas-carga/k6-summary.json`](pruebas-carga/k6-summary.json).

### 4.1 Lectura

- La navegación concurrente (30 VUs) se mantiene por debajo de **2 ms** de p95:
  el cuello no está en HTML/JS/PCK, sino en la descarga inicial del runtime.
- Las 6 descargas completas de 38 MB terminaron con p95 de **81 ms** en
  loopback; todas las comprobaciones de integridad del cuerpo pasaron.
- No hubo errores HTTP ni timeouts. El servidor de desarrollo (ahora con hilos)
  no fue el límite en esta prueba.

## 5. Limitaciones e interpretación

1. **Loopback no es Internet.** En una red real hay latencia, pérdida y ancho
   de banda compartido; los valores absolutos no se trasladan a producción.
2. **El servidor es de desarrollo.** Para publicar se recomienda nginx, GitHub
   Pages/itch.io o un CDN, con compresión Brotli/gzip para el WASM y caché
   `immutable` para los artefactos con hash.
3. **La prueba mide distribución, no gameplay.** k6 descarga los archivos; la
   lógica del juego se valida con `tools/test.sh` (21 comprobaciones e2e).
4. **El primer arranque pesa 38 MB.** Es el costo del runtime de Godot 4; se
   mitiga con caché y, si se publica en itch.io, con su CDN.

## 6. Conclusión

La build web soporta **33 usuarios concurrentes** en el escenario probado con
**0 % de errores** y holgura amplia frente a los umbrales. El siguiente paso de
endurecimiento sería repetir la prueba contra un servidor de producción con
compresión y límite de ancho de banda, y añadir un escenario móvil (3G/4G).
