#!/usr/bin/env python3
"""Métricas estáticas de los scripts GDScript del proyecto.

No sustituye a gdlint/gdformat: complementa el análisis con tamaño, funciones,
complejidad ciclomática aproximada, anidamiento y deuda técnica.
"""
from __future__ import annotations

import argparse
import json
import re
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FUNC = re.compile(r"^(?:static\s+)?func\s+([A-Za-z_]\w*)\s*\(")
COMPLEX = re.compile(r"\b(if|elif|for|while|match|and|or)\b")
CLASS = re.compile(r"^class_name\s+([A-Za-z_]\w*)", re.MULTILINE)
EXTENDS = re.compile(r"^extends\s+([A-Za-z_]\w*)", re.MULTILINE)


def analyze_file(path: Path) -> dict:
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()
    blank = 0
    comments = 0
    code = 0
    long_lines = 0
    trailing = 0
    max_indent = 0
    for line in lines:
        stripped = line.strip()
        if not stripped:
            blank += 1
        elif stripped.startswith("#"):
            comments += 1
        else:
            code += 1
        if len(line) > 100:
            long_lines += 1
        if line.rstrip() != line:
            trailing += 1
        if stripped and not stripped.startswith("#"):
            indent = len(line) - len(line.lstrip("\t"))
            max_indent = max(max_indent, indent)

    functions: list[dict] = []
    starts = [(i, m.group(1)) for i, line in enumerate(lines) for m in [FUNC.match(line)] if m]
    for index, (start, name) in enumerate(starts):
        end = starts[index + 1][0] if index + 1 < len(starts) else len(lines)
        body = lines[start:end]
        body_code = []
        for line in body:
            stripped = line.strip()
            if stripped and not stripped.startswith("#"):
                body_code.append(line)
        complexity = 1 + sum(len(COMPLEX.findall(line)) for line in body_code)
        functions.append(
            {
                "name": name,
                "line": start + 1,
                "length": end - start,
                "code_lines": len(body_code),
                "complexity": complexity,
            }
        )

    match_class = CLASS.search(text)
    match_extends = EXTENDS.search(text)
    signals = len(re.findall(r"^signal\s+\w+", text, re.MULTILINE))
    consts = len(re.findall(r"^const\s+\w+", text, re.MULTILINE))
    prints = len(re.findall(r"\bprint\(", text))
    todos = len(re.findall(r"\b(TODO|FIXME|HACK)\b", text))

    return {
        "file": str(path.relative_to(ROOT)),
        "loc": len(lines),
        "code": code,
        "comments": comments,
        "blank": blank,
        "functions": functions,
        "function_count": len(functions),
        "avg_function_length": round(sum(f["length"] for f in functions) / len(functions), 1)
        if functions
        else 0,
        "max_function_length": max((f["length"] for f in functions), default=0),
        "max_function": max(functions, key=lambda f: f["length"], default={}).get("name", ""),
        "avg_complexity": round(sum(f["complexity"] for f in functions) / len(functions), 1)
        if functions
        else 0,
        "max_complexity": max((f["complexity"] for f in functions), default=0),
        "max_complexity_function": max(functions, key=lambda f: f["complexity"], default={}).get(
            "name", ""
        ),
        "max_indent": max_indent,
        "long_lines": long_lines,
        "trailing_spaces": trailing,
        "class_name": match_class.group(1) if match_class else "",
        "extends": match_extends.group(1) if match_extends else "",
        "signals": signals,
        "consts": consts,
        "prints": prints,
        "todos": todos,
    }


def markdown(files: list[dict], generated: str) -> str:
    total_lines = sum(f["loc"] for f in files)
    total_code = sum(f["code"] for f in files)
    total_funcs = sum(f["function_count"] for f in files)
    all_funcs = [(f["file"], fn) for f in files for fn in f["functions"]]
    avg_cx = round(sum(fn["complexity"] for _, fn in all_funcs) / len(all_funcs), 1)
    max_cx = max(all_funcs, key=lambda item: item[1]["complexity"], default=(None, {"complexity": 0, "name": ""}))
    longest = max(all_funcs, key=lambda item: item[1]["length"], default=(None, {"length": 0, "name": ""}))

    rows = []
    for f in files:
        rows.append(
            "| `{file}` | {loc} | {code} | {function_count} | {avg_complexity} | "
            "{max_complexity} (`{max_complexity_function}`) | {max_function_length} "
            "(`{max_function}`) | {long_lines} | {max_indent} |".format(**f)
        )

    top = sorted(all_funcs, key=lambda item: (item[1]["complexity"], item[1]["length"]), reverse=True)[:12]
    top_rows = [
        f"| `{path}` | `{fn['name']}` | {fn['line']} | {fn['length']} | {fn['complexity']} |"
        for path, fn in top
    ]

    debt = []
    for f in files:
        if f["todos"]:
            debt.append(f"- `{f['file']}`: {f['todos']} marca(s) TODO/FIXME/HACK.")
        if f["prints"]:
            debt.append(f"- `{f['file']}`: {f['prints']} llamada(s) a `print` (revisar si son de depuración).")
        if f["long_lines"]:
            debt.append(f"- `{f['file']}`: {f['long_lines']} línea(s) de más de 100 caracteres.")
        if f["trailing_spaces"]:
            debt.append(f"- `{f['file']}`: {f['trailing_spaces']} línea(s) con espacios finales.")
    if not debt:
        debt.append("- Sin marcas de deuda detectadas en el análisis automático.")

    return f"""# Métricas de código GDScript

Generado por `tools/gd_metrics.py` · {generated}

## Resumen

| Métrica | Valor |
|---|---|
| Archivos analizados | {len(files)} |
| Líneas totales | {total_lines} |
| Líneas de código (sin blancos ni comentarios) | {total_code} |
| Funciones | {total_funcs} |
| Complejidad ciclomática media (aprox.) | {avg_cx} |
| Complejidad máxima | {max_cx[1]['complexity']} (`{max_cx[1]['name']}` en `{max_cx[0]}`) |
| Función más larga | {longest[1]['length']} líneas (`{longest[1]['name']}` en `{longest[0]}`) |

> La complejidad es una aproximación: cuenta `if/elif/for/while/match/and/or`
> sobre el cuerpo de cada función y suma 1 (complejidad base). No mide
> complejidad cognitiva ni de datos.

## Por archivo

| Archivo | LOC | Código | Funciones | Cx media | Cx máx | Función más larga | Líneas >100 | Indent. máx |
|---|---:|---:|---:|---:|---|---:|---:|---:|
{chr(10).join(rows)}

## Top de funciones por complejidad

| Archivo | Función | Línea | Líneas | Cx |
|---|---|---:|---:|---:|
{chr(10).join(top_rows)}

## Deuda técnica detectada

{chr(10).join(debt)}
"""


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out-dir", type=Path, default=ROOT / "docs" / "analisis")
    args = parser.parse_args()
    args.out_dir.mkdir(parents=True, exist_ok=True)
    paths = sorted(list((ROOT / "scripts").glob("*.gd")) + list((ROOT / "tests").glob("*.gd")))
    files = [analyze_file(path) for path in paths]
    generated = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    (args.out_dir / "metricas.json").write_text(
        json.dumps({"generated": generated, "files": files}, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )
    (args.out_dir / "METRICAS.md").write_text(markdown(files, generated), encoding="utf-8")
    print(f"métricas: {args.out_dir / 'METRICAS.md'}")
    print(
        f"archivos={len(files)} líneas={sum(f['loc'] for f in files)} "
        f"funciones={sum(f['function_count'] for f in files)}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
