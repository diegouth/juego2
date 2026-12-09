#!/usr/bin/env python3
"""Convierte las bitácoras JSONL del juego en una base SQLite y un visor HTML.

Uso:
    python3 tools/audit_db.py                 # importa docs/auditoria/logs/*.jsonl
    python3 tools/audit_db.py --verify        # solo verifica la cadena de hashes
    python3 tools/audit_db.py --summary       # resume sesiones y eventos
    python3 tools/audit_db.py --logs DIR --db DB --html HTML

La cadena de cada sesión se calcula igual que en `scripts/audit_log.gd`:
    sha256(seq|ts|session|event|level|score|hearts|detail|prev)
"""
from __future__ import annotations

import argparse
import hashlib
import html
import json
import sqlite3
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_LOGS = ROOT / "docs" / "auditoria" / "logs"
DEFAULT_DB = ROOT / "docs" / "auditoria" / "auditoria.db"
DEFAULT_HTML = ROOT / "docs" / "auditoria" / "visor.html"
GENESIS = "0" * 64


def payload(ev: dict) -> str:
    return "|".join(
        [
            str(int(ev.get("seq", 0))),
            str(int(ev.get("ts", 0))),
            str(ev.get("session", "")),
            str(ev.get("event", "")),
            str(int(ev.get("level", 0))),
            str(int(ev.get("score", 0))),
            str(int(ev.get("hearts", 0))),
            str(ev.get("detail", "")),
            str(ev.get("prev", "")),
        ]
    )


def verify_events(events: list[dict]) -> tuple[bool, str]:
    prev = GENESIS
    for index, ev in enumerate(events):
        if str(ev.get("prev", "")) != prev:
            return False, f"evento {index}: prev no coincide"
        expected = hashlib.sha256(payload(ev).encode("utf-8")).hexdigest()
        if expected != str(ev.get("hash", "")):
            return False, f"evento {index}: hash alterado"
        prev = str(ev.get("hash", ""))
    return True, "cadena válida"


def load_sessions(logs_dir: Path) -> list[dict]:
    sessions: list[dict] = []
    for path in sorted(logs_dir.glob("*.jsonl")):
        events: list[dict] = []
        for line in path.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if not line:
                continue
            try:
                events.append(json.loads(line))
            except json.JSONDecodeError as exc:
                print(f"AVISO: {path.name}: {exc}", file=sys.stderr)
        if not events:
            continue
        chain_ok, detail = verify_events(events)
        session_id = str(events[0].get("session") or path.stem)
        by_name = {}
        for ev in events:
            by_name[ev.get("event", "")] = by_name.get(ev.get("event", ""), 0) + 1
        last = events[-1]
        sessions.append(
            {
                "id": session_id,
                "started_at": datetime.fromtimestamp(
                    int(events[0]["ts"]) / 1000, tz=timezone.utc
                ).isoformat(timespec="seconds"),
                "ended_at": datetime.fromtimestamp(
                    int(last["ts"]) / 1000, tz=timezone.utc
                ).isoformat(timespec="seconds"),
                "events": len(events),
                "coins": by_name.get("coin_collected", 0),
                "keys": by_name.get("key_collected", 0),
                "damage": by_name.get("damage", 0),
                "levels": by_name.get("level_completed", 0),
                "final_score": int(last.get("score", 0)),
                "won": 1 if by_name.get("game_won", 0) else 0,
                "chain_ok": 1 if chain_ok else 0,
                "chain_detail": detail,
                "source": path.name,
                "events_data": events,
            }
        )
    return sessions


def connect(db_path: Path) -> sqlite3.Connection:
    db_path.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(db_path)
    conn.executescript(
        """
        CREATE TABLE IF NOT EXISTS sessions (
            id TEXT PRIMARY KEY,
            started_at TEXT NOT NULL,
            ended_at TEXT NOT NULL,
            events INTEGER NOT NULL,
            coins INTEGER NOT NULL,
            keys INTEGER NOT NULL,
            damage INTEGER NOT NULL,
            levels INTEGER NOT NULL,
            final_score INTEGER NOT NULL,
            won INTEGER NOT NULL,
            chain_ok INTEGER NOT NULL,
            source TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS events (
            session TEXT NOT NULL,
            seq INTEGER NOT NULL,
            ts INTEGER NOT NULL,
            event TEXT NOT NULL,
            level INTEGER NOT NULL,
            score INTEGER NOT NULL,
            hearts INTEGER NOT NULL,
            detail TEXT NOT NULL,
            prev TEXT NOT NULL,
            hash TEXT NOT NULL,
            PRIMARY KEY (session, seq)
        );
        CREATE TABLE IF NOT EXISTS artifacts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            version TEXT NOT NULL,
            kind TEXT NOT NULL,
            file TEXT NOT NULL,
            sha256 TEXT NOT NULL,
            bytes INTEGER NOT NULL,
            recorded_at TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS commits (
            sha TEXT PRIMARY KEY,
            tag TEXT,
            subject TEXT NOT NULL,
            author TEXT NOT NULL,
            date TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS checks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            result TEXT NOT NULL,
            detail TEXT NOT NULL,
            recorded_at TEXT NOT NULL
        );
        """
    )
    return conn


def import_sessions(conn: sqlite3.Connection, sessions: list[dict]) -> None:
    for session in sessions:
        conn.execute(
            """INSERT OR REPLACE INTO sessions
               (id, started_at, ended_at, events, coins, keys, damage, levels,
                final_score, won, chain_ok, source)
               VALUES (?,?,?,?,?,?,?,?,?,?,?,?)""",
            (
                session["id"],
                session["started_at"],
                session["ended_at"],
                session["events"],
                session["coins"],
                session["keys"],
                session["damage"],
                session["levels"],
                session["final_score"],
                session["won"],
                session["chain_ok"],
                session["source"],
            ),
        )
        conn.execute("DELETE FROM events WHERE session = ?", (session["id"],))
        for ev in session["events_data"]:
            conn.execute(
                """INSERT INTO events
                   (session, seq, ts, event, level, score, hearts, detail, prev, hash)
                   VALUES (?,?,?,?,?,?,?,?,?,?)""",
                (
                    session["id"],
                    int(ev["seq"]),
                    int(ev["ts"]),
                    str(ev["event"]),
                    int(ev["level"]),
                    int(ev["score"]),
                    int(ev["hearts"]),
                    str(ev["detail"]),
                    str(ev["prev"]),
                    str(ev["hash"]),
                ),
            )


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def import_artifacts(conn: sqlite3.Connection, version: str) -> None:
    conn.execute("DELETE FROM artifacts")
    now = datetime.now(timezone.utc).isoformat(timespec="seconds")
    for path in sorted((ROOT / "build").glob(f"*{version}*")):
        if not path.is_file() or path.suffix not in {".apk", ".zip"}:
            continue
        conn.execute(
            """INSERT INTO artifacts (version, kind, file, sha256, bytes, recorded_at)
               VALUES (?,?,?,?,?,?)""",
            (
                version,
                path.suffix.lstrip(".").upper(),
                str(path.relative_to(ROOT)),
                sha256_file(path),
                path.stat().st_size,
                now,
            ),
        )


def git(*args: str) -> str:
    return subprocess.check_output(["git", *args], cwd=ROOT, text=True).strip()


def import_commits(conn: sqlite3.Connection, limit: int = 20) -> None:
    conn.execute("DELETE FROM commits")
    try:
        raw = git("log", f"-{limit}", "--pretty=format:%H%x1f%ad%x1f%an%x1f%s", "--date=short")
    except (subprocess.CalledProcessError, FileNotFoundError):
        return
    for line in raw.splitlines():
        parts = line.split("\x1f")
        if len(parts) != 4:
            continue
        sha, date, author, subject = parts
        try:
            tag = git("tag", "--points-at", sha)
        except subprocess.CalledProcessError:
            tag = ""
        conn.execute(
            "INSERT OR REPLACE INTO commits (sha, tag, subject, author, date) VALUES (?,?,?,?,?)",
            (sha, tag, subject, author, date),
        )


def add_check(conn: sqlite3.Connection, name: str, result: str, detail: str = "") -> None:
    conn.execute(
        "INSERT INTO checks (name, result, detail, recorded_at) VALUES (?,?,?,?)",
        (name, result, detail, datetime.now(timezone.utc).isoformat(timespec="seconds")),
    )


def render_html(conn: sqlite3.Connection, db_path: Path, version: str) -> str:
    sessions = conn.execute(
        """SELECT id, started_at, ended_at, events, coins, keys, damage, levels,
                  final_score, won, chain_ok, source
           FROM sessions ORDER BY started_at DESC"""
    ).fetchall()
    events = conn.execute(
        """SELECT session, seq, ts, event, level, score, hearts, detail, hash
           FROM events ORDER BY ts DESC, seq DESC LIMIT 500"""
    ).fetchall()
    artifacts = conn.execute(
        "SELECT version, kind, file, sha256, bytes FROM artifacts ORDER BY kind"
    ).fetchall()
    commits = conn.execute(
        "SELECT sha, tag, subject, author, date FROM commits ORDER BY date DESC"
    ).fetchall()
    checks = conn.execute(
        "SELECT name, result, detail, recorded_at FROM checks ORDER BY id"
    ).fetchall()

    total_events = sum(row[3] for row in sessions)
    coins = sum(row[4] for row in sessions)
    keys = sum(row[5] for row in sessions)
    damage = sum(row[6] for row in sessions)
    chain_ok = all(row[10] for row in sessions) if sessions else True
    db_hash = sha256_file(db_path)

    rows_sessions = []
    for row in sessions:
        sid, started, ended, count, c, k, dmg, levels, score, won, ok, source = row
        badge = '<span class="ok">VERIFICADA</span>' if ok else '<span class="bad">ALTERADA</span>'
        result = "VICTORIA" if won else "EN CURSO / DERROTA"
        rows_sessions.append(
            f"<tr><td>{html.escape(sid)}</td><td>{html.escape(started)}</td>"
            f"<td>{count}</td><td>{c}</td><td>{k}</td><td>{dmg}</td><td>{levels}</td>"
            f"<td>{score}</td><td>{result}</td><td>{badge}</td>"
            f"<td><code>{html.escape(source)}</code></td></tr>"
        )

    rows_events = []
    for session, seq, ts, event, level, score, hearts, detail, digest in events:
        when = datetime.fromtimestamp(ts / 1000, tz=timezone.utc).strftime("%H:%M:%S")
        rows_events.append(
            f"<tr data-event=\"{html.escape(event)}\"><td>{html.escape(session)}</td>"
            f"<td>{seq}</td><td>{when}</td><td><b>{html.escape(event)}</b></td>"
            f"<td>{level + 1}</td><td>{score}</td><td>{hearts}</td>"
            f"<td>{html.escape(detail)}</td><td><code>{html.escape(digest[:16])}…</code></td></tr>"
        )

    rows_artifacts = "".join(
        f"<tr><td>{html.escape(v)}</td><td>{html.escape(k)}</td><td><code>{html.escape(f)}</code></td>"
        f"<td><code>{html.escape(h[:24])}…</code></td><td>{size:,}</td></tr>"
        for v, k, f, h, size in artifacts
    )
    rows_commits = "".join(
        f"<tr><td><code>{html.escape(sha[:10])}</code></td><td>{html.escape(tag)}</td>"
        f"<td>{html.escape(subject)}</td><td>{html.escape(author)}</td><td>{html.escape(date)}</td></tr>"
        for sha, tag, subject, author, date in commits
    )
    rows_checks = "".join(
        f"<tr><td>{html.escape(name)}</td><td><b>{html.escape(result)}</b></td>"
        f"<td>{html.escape(detail)}</td><td>{html.escape(when)}</td></tr>"
        for name, result, detail, when in checks
    )

    return f"""<!doctype html>
<html lang="es"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Auditoría — La Llave del Laberinto v{version}</title>
<style>
:root {{ color-scheme: dark; --bg:#0d0f16; --panel:#151925; --ink:#f4f1e6; --dim:#9aa0b5; --gold:#f2c14e; --green:#7fd1ae; --red:#e5484d; --line:#2f3547; }}
* {{ box-sizing: border-box; }}
body {{ margin:0; font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; background:var(--bg); color:var(--ink); }}
header {{ padding:28px 32px; border-bottom:1px solid var(--line); background:linear-gradient(120deg,#151925,#0d0f16); }}
h1 {{ margin:0; font-size:24px; color:var(--gold); letter-spacing:0.04em; }}
h2 {{ color:var(--gold); font-size:15px; margin:32px 0 10px; }}
p.sub {{ color:var(--dim); margin:8px 0 0; font-size:13px; }}
.wrap {{ padding:0 32px 48px; }}
.cards {{ display:grid; grid-template-columns:repeat(auto-fit,minmax(150px,1fr)); gap:12px; margin-top:20px; }}
.card {{ background:var(--panel); border:1px solid var(--line); padding:14px; }}
.card b {{ display:block; font-size:24px; color:var(--gold); }}
.card span {{ color:var(--dim); font-size:11px; text-transform:uppercase; }}
table {{ width:100%; border-collapse:collapse; font-size:12px; background:var(--panel); }}
th, td {{ border:1px solid var(--line); padding:7px 9px; text-align:left; vertical-align:top; }}
th {{ color:var(--gold); background:#10131d; position:sticky; top:0; }}
tr:nth-child(even) td {{ background:#12151f; }}
code {{ color:#bfe3ff; }}
.ok {{ color:var(--green); font-weight:bold; }}
.bad {{ color:var(--red); font-weight:bold; }}
.tools {{ display:flex; gap:10px; flex-wrap:wrap; margin:12px 0; }}
input, select {{ background:#0d0f16; color:var(--ink); border:1px solid var(--line); padding:8px 10px; font:inherit; font-size:12px; }}
.note {{ color:var(--dim); font-size:12px; line-height:1.6; }}
footer {{ color:var(--dim); font-size:11px; padding:18px 32px; border-top:1px solid var(--line); }}
</style></head><body>
<header>
  <h1>🔑 Trazabilidad y auditoría</h1>
  <p class="sub">La Llave del Laberinto <b>v{version}</b> · cadena SHA-256 · SQLite + visor HTML</p>
</header>
<div class="wrap">
  <div class="cards">
    <div class="card"><b>{len(sessions)}</b><span>sesiones</span></div>
    <div class="card"><b>{total_events}</b><span>eventos</span></div>
    <div class="card"><b>{coins}</b><span>monedas</span></div>
    <div class="card"><b>{keys}</b><span>llaves</span></div>
    <div class="card"><b>{damage}</b><span>golpes</span></div>
    <div class="card"><b class="{'ok' if chain_ok else 'bad'}">{'OK' if chain_ok else 'FALLA'}</b><span>integridad</span></div>
  </div>

  <h2>1. Sesiones</h2>
  <table><thead><tr><th>Sesión</th><th>Inicio (UTC)</th><th>Eventos</th><th>Monedas</th><th>Llaves</th><th>Golpes</th><th>Niveles</th><th>Puntos</th><th>Resultado</th><th>Cadena</th><th>Archivo</th></tr></thead>
  <tbody>{''.join(rows_sessions) or '<tr><td colspan="11">Sin sesiones</td></tr>'}</tbody></table>

  <h2>2. Eventos (últimos 500)</h2>
  <div class="tools">
    <input id="q" placeholder="Filtrar por evento o detalle…" size="36">
    <select id="ev"><option value="">Todos los eventos</option></select>
  </div>
  <table><thead><tr><th>Sesión</th><th>Seq</th><th>Hora UTC</th><th>Evento</th><th>Nivel</th><th>Puntos</th><th>Vidas</th><th>Detalle</th><th>Hash</th></tr></thead>
  <tbody id="events">{''.join(rows_events) or '<tr><td colspan="9">Sin eventos</td></tr>'}</tbody></table>

  <h2>3. Artefactos de la release</h2>
  <table><thead><tr><th>Versión</th><th>Formato</th><th>Archivo</th><th>SHA-256</th><th>Bytes</th></tr></thead>
  <tbody>{rows_artifacts or '<tr><td colspan="5">Sin artefactos (compila el APK y la web)</td></tr>'}</tbody></table>

  <h2>4. Trazabilidad de commits</h2>
  <table><thead><tr><th>Commit</th><th>Tag</th><th>Asunto</th><th>Autor</th><th>Fecha</th></tr></thead>
  <tbody>{rows_commits or '<tr><td colspan="5">Sin commits</td></tr>'}</tbody></table>

  <h2>5. Comprobaciones</h2>
  <table><thead><tr><th>Comprobación</th><th>Resultado</th><th>Detalle</th><th>Fecha</th></tr></thead>
  <tbody>{rows_checks or '<tr><td colspan="4">Sin comprobaciones registradas</td></tr>'}</tbody></table>

  <h2>6. Integridad</h2>
  <p class="note">
    Cada sesión se encadena con SHA-256: <code>hash_i = SHA256(prev_i | payload_i)</code>.
    Si se altera un evento, su hash o el <code>prev</code> deja de coincidir y la sesión se marca
    como <span class="bad">ALTERADA</span>. La base completa también se resume con su propio SHA-256.
  </p>
  <p class="note">SHA-256 de <code>{html.escape(str(db_path.relative_to(ROOT)))}</code>: <code>{db_hash}</code></p>
</div>
<footer>Generado por <code>tools/audit_db.py</code> · {datetime.now(timezone.utc).isoformat(timespec="seconds")} UTC · La Llave del Laberinto v{version}</footer>
<script>
const q = document.getElementById('q');
const ev = document.getElementById('ev');
const rows = [...document.querySelectorAll('#events tr')];
const names = [...new Set(rows.map(r => r.dataset.event).filter(Boolean))].sort();
for (const n of names) {{ const o = document.createElement('option'); o.value = n; o.textContent = n; ev.appendChild(o); }}
function filter() {{
  const text = q.value.toLowerCase(); const kind = ev.value;
  for (const r of rows) {{
    const okText = !text || r.textContent.toLowerCase().includes(text);
    const okKind = !kind || r.dataset.event === kind;
    r.style.display = okText && okKind ? '' : 'none';
  }}
}}
q.addEventListener('input', filter); ev.addEventListener('change', filter);
</script>
</body></html>"""


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--logs", type=Path, default=DEFAULT_LOGS)
    parser.add_argument("--db", type=Path, default=DEFAULT_DB)
    parser.add_argument("--html", type=Path, default=DEFAULT_HTML)
    parser.add_argument("--version", default="1.0.0")
    parser.add_argument("--verify", action="store_true")
    parser.add_argument("--summary", action="store_true")
    args = parser.parse_args()

    sessions = load_sessions(args.logs)
    if args.verify:
        ok = True
        for session in sessions:
            status = "OK" if session["chain_ok"] else "ALTERADA"
            print(f"{session['id']}: {status} ({session['events']} eventos) — {session['chain_detail']}")
            ok = ok and bool(session["chain_ok"])
        print(f"RESULTADO: {'cadena verificada' if ok else 'se detectaron alteraciones'}")
        return 0 if ok else 1

    if args.summary:
        print(f"Sesiones: {len(sessions)} · Eventos: {sum(s['events'] for s in sessions)}")
        for session in sessions:
            print(
                f"  {session['id']}: {session['events']} eventos, "
                f"{session['coins']} monedas, {session['keys']} llaves, "
                f"{session['damage']} golpes, {session['final_score']} pts, "
                f"cadena {'OK' if session['chain_ok'] else 'ALTERADA'}"
            )
        return 0

    conn = connect(args.db)
    import_sessions(conn, sessions)
    import_artifacts(conn, args.version)
    import_commits(conn)
    add_check(conn, "cadena de auditoría", "OK" if all(s["chain_ok"] for s in sessions) else "FALLA",
              f"{len(sessions)} sesión(es), {sum(s['events'] for s in sessions)} evento(s)")
    conn.commit()
    args.html.write_text(render_html(conn, args.db, args.version), encoding="utf-8")
    conn.close()
    print(f"DB: {args.db.relative_to(ROOT)}")
    print(f"Visor: {args.html.relative_to(ROOT)}")
    print(f"Sesiones importadas: {len(sessions)} · Eventos: {sum(s['events'] for s in sessions)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
