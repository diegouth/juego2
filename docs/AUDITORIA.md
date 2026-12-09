# 🧾 Trazabilidad y auditoría — `v1.0.0`

**Módulo:** M3 · **Código:** `scripts/audit_log.gd`, `scripts/audit_viewer.gd`,
`scenes/audit.tscn`, `tools/audit_db.py`
**Datos:** `docs/auditoria/logs/*.jsonl`, `docs/auditoria/auditoria.db`,
`docs/auditoria/visor.html`

---

## 1. Qué se registra

Cada partida crea una sesión con un identificador único y escribe **una línea
JSON por evento** en `user://audit/session-<id>.jsonl` (en escritorio,
`~/.local/share/godot/app_userdata/La Llave del Laberinto/audit/`).

| Evento | Cuándo ocurre | Campos útiles |
|---|---|---|
| `session_start` | Arranca la aplicación | versión |
| `menu_opened` | Se abre el menú | versión |
| `run_started` | Se pulsa Jugar | nivel 1 |
| `level_loaded` | Se carga un nivel | nivel |
| `coin_collected` | Se toca una moneda | +10 puntos |
| `key_collected` | Se toca la llave | +50 puntos |
| `damage` | Pincho o enemigo | corazones restantes |
| `player_down` | Se agotan los corazones | 0 corazones |
| `door_locked` | Se toca la puerta sin llave | aviso |
| `level_completed` | Se cruza la puerta | nivel superado |
| `game_won` | Se cruza la última puerta | victoria |
| `run_finished` | Se muestra el fin | puntaje y récord |
| `run_abandoned` | `Esc` vuelve al menú | abandono |
| `credits_opened` / `audit_viewed` | Se abren esas pantallas | versión / visor |

Cada evento tiene la forma:

```json
{
  "seq": 6,
  "ts": 1796841554656,
  "session": "20261209-113914-4138",
  "event": "damage",
  "level": 0,
  "score": 60,
  "hearts": 2,
  "detail": "-1 corazon(es)",
  "prev": "33e20605c68880d60ad4489e151fcd664102609f35f9ed03bc8612fa7d94741f",
  "hash": "c4ea79b11dd2b3a8f7a2aa86b7a4ee32492590b3c7d77d2ef85e22ca15a4c339"
}
```

## 2. Cadena de hashes (integridad)

```
hash_i = SHA256(seq_i | ts_i | session_i | event_i | level_i
                | score_i | hearts_i | detail_i | prev_i)
prev_0 = "0000…0000" (64 ceros)
prev_i = hash_{i-1}
```

La misma fórmula está implementada en **GDScript** (`AuditLog._payload`) y en
**Python** (`tools/audit_db.py::payload`). Si se cambia un evento, su hash deja
de coincidir; si se borra uno, el `prev` del siguiente deja de coincidir. El
visor del juego y la herramienta de escritorio marcan la sesión como
**ALTERADA**.

> La cadena detecta alteraciones, no las impide. Para inmutabilidad real haría
> falta firma digital o envío a un servidor; se documenta como trabajo futuro.

## 3. Visor dentro del juego

`Menú → REGISTRO` abre `scenes/audit.tscn`. Muestra:

- Sesión (nombre del archivo).
- Estado de la cadena (`VERIFICADA` / `ALTERADA`).
- Número de eventos.
- Tabla con seq, hora, evento, nivel, puntos y vidas.
- Botones **Actualizar** y **Volver**.

![Visor de auditoría](screenshots/06-auditoria.png)

## 4. Base de datos SQLite

```bash
# Importar los JSONL versionados y generar el visor HTML
python3 tools/audit_db.py

# Solo verificar la cadena
python3 tools/audit_db.py --verify

# Resumen por sesión
python3 tools/audit_db.py --summary
```

Resultado de la última ejecución:

```
20261209-113914-4138: OK (9 eventos) — cadena válida
20261209-114259-0251: OK (11 eventos) — cadena válida
20261209-114759-9603: OK (9 eventos) — cadena válida
20261209-115831-9546: OK (14 eventos) — cadena válida
RESULTADO: cadena verificada
Sesiones importadas: 4 · Eventos: 43
```

### 4.1 Esquema

```sql
sessions(id TEXT PK, started_at, ended_at, events, coins, keys, damage,
         levels, final_score, won, chain_ok, source)
events(session, seq, ts, event, level, score, hearts, detail, prev, hash,
       PRIMARY KEY(session, seq))
artifacts(id, version, kind, file, sha256, bytes, recorded_at)
commits(sha PK, tag, subject, author, date)
checks(id, name, result, detail, recorded_at)
```

### 4.2 Consultas de ejemplo

```sql
-- Sesiones con su integridad
SELECT id, events, coins, keys, damage, final_score, won,
       CASE chain_ok WHEN 1 THEN 'OK' ELSE 'ALTERADA' END AS cadena
FROM sessions ORDER BY started_at DESC;

-- Eventos de una sesión, en orden
SELECT seq, datetime(ts/1000, 'unixepoch') AS hora, event, level, score, hearts, detail
FROM events WHERE session = '20261209-115831-9546' ORDER BY seq;

-- Resumen de eventos por tipo
SELECT event, COUNT(*) AS veces FROM events GROUP BY event ORDER BY veces DESC;

-- Artefactos y su hash
SELECT version, kind, file, substr(sha256, 1, 16) || '…' AS sha, bytes
FROM artifacts;
```

## 5. Visor HTML

`docs/auditoria/visor.html` es un tablero autocontenido (sin CDN) con:

1. Tarjetas: sesiones, eventos, monedas, llaves, golpes e integridad.
2. Tabla de sesiones con badge de cadena.
3. Tabla de eventos con filtro por texto y por tipo.
4. Artefactos de la release con SHA-256.
5. Trazabilidad de commits y tags.
6. Comprobaciones (tests, integridad) y hash de la propia DB.

Abrir con:

```bash
xdg-open docs/auditoria/visor.html
```

## 6. Datos versionados

| Archivo | Contenido |
|---|---|
| `docs/auditoria/logs/*.jsonl` | 4 sesiones reales/generadas por el juego (43 eventos) |
| `docs/auditoria/auditoria.db` | SQLite con sesiones, eventos, artefactos, commits y checks |
| `docs/auditoria/visor.html` | Tablero de consulta |
| `tests/audit_demo.tscn` | Fixture que genera una sesión completa (14 eventos) |

## 7. Limitaciones

- En Android, el archivo vive en el almacenamiento privado de la app; para
  extraerlo se usa `adb shell run-as com.equipo.llavedellaberinto cat ...` o una
  build de depuración.
- El visor del juego muestra los últimos 24 eventos de la sesión actual (o de la
  última sesión jugada si la actual solo tiene el arranque).
- No hay rotación automática de archivos; una sesión = un archivo, y el
  importador de escritorio deduplica por `(session, seq)`.
- No se registran datos personales ni identificadores del dispositivo.
