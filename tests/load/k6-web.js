// Prueba de carga de la versión web de La Llave del Laberinto.
//
// Uso:
//   ./tools/serve_web.sh &                       # build/web en :8060
//   k6 run tests/load/k6-web.js
//   BASE_URL=http://127.0.0.1:8060 k6 run tests/load/k6-web.js
//
// Escenario "assets": navegación concurrente (HTML, JS y paquete del juego).
// Escenario "wasm": descargas completas del runtime WebAssembly (38 MB).
import http from "k6/http";
import { check, sleep } from "k6";
import { Rate } from "k6/metrics";

const BASE = __ENV.BASE_URL || "http://127.0.0.1:8060";
const cacheBust = new Rate("cache_bust_ok");

export const options = {
  scenarios: {
    assets: {
      executor: "ramping-vus",
      exec: "assets",
      startVUs: 1,
      stages: [
        { duration: "5s", target: 10 },
        { duration: "10s", target: 30 },
        { duration: "5s", target: 0 },
      ],
      gracefulRampDown: "3s",
    },
    wasm: {
      executor: "per-vu-iterations",
      exec: "wasm",
      vus: 3,
      iterations: 2,
      maxDuration: "40s",
    },
  },
  thresholds: {
    http_req_failed: ["rate<0.01"],
    "http_req_duration{scenario:assets}": ["p(95)<500"],
    "http_req_duration{scenario:wasm}": ["p(95)<5000"],
    checks: ["rate>0.99"],
  },
};

export function assets() {
  const paths = ["/", "/index.js", "/index.pck"];
  for (const path of paths) {
    const res = http.get(BASE + path, { tags: { asset: path } });
    check(res, {
      "assets: status 200": (r) => r.status === 200,
      "assets: cuerpo no vacío": (r) => r.body && r.body.length > 0,
    });
    cacheBust.add(res.headers["Cache-Control"] !== "no-store");
  }
  sleep(0.5);
}

export function wasm() {
  const res = http.get(BASE + "/index.wasm", { tags: { asset: "index.wasm" } });
  check(res, {
    "wasm: status 200": (r) => r.status === 200,
    "wasm: runtime completo": (r) => r.body && r.body.length > 30 * 1024 * 1024,
  });
  sleep(0.2);
}
