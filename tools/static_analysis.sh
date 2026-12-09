#!/usr/bin/env bash
# Análisis estático: formato (gdformat), lint (gdlint) y métricas propias.
# Requisitos: python3 y gdtoolkit (pip install gdtoolkit).
set -uo pipefail
cd "$(dirname "$0")/.."
OUT="docs/analisis"
PYTHON="${PYTHON:-python3}"
GDFORMAT="${GDFORMAT:-gdformat}"
GDLINT="${GDLINT:-gdlint}"
mkdir -p "$OUT"

echo "== gdformat --check ==" | tee "$OUT/formato.txt"
"$GDFORMAT" --check scripts tests >>"$OUT/formato.txt" 2>&1
FMT=$?
echo "== gdlint ==" | tee "$OUT/lint.txt"
"$GDLINT" scripts tests >>"$OUT/lint.txt" 2>&1
LINT=$?
"$PYTHON" tools/gd_metrics.py --out-dir "$OUT"
METRICS=$?

{
  echo "# Resumen del análisis estático"
  echo
  echo "- Fecha: $(date -u '+%Y-%m-%d %H:%M UTC')"
  echo "- gdformat --check: $([ "$FMT" -eq 0 ] && echo 'sin cambios pendientes' || echo "código de salida $FMT")"
  echo "- gdlint: $([ "$LINT" -eq 0 ] && echo 'sin problemas' || echo "código de salida $LINT")"
  echo "- Métricas: $([ "$METRICS" -eq 0 ] && echo 'generadas' || echo 'error')"
  echo
  echo "Archivos: \`formato.txt\`, \`lint.txt\`, \`METRICAS.md\`, \`metricas.json\`."
} >"$OUT/RESUMEN.md"

cat "$OUT/RESUMEN.md"
if [ $FMT -ne 0 ] || [ $LINT -ne 0 ] || [ $METRICS -ne 0 ]; then
  exit 1
fi
