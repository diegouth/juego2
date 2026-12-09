# 🔍 Análisis de código estático — `v1.0.0`

**Proyecto:** *La Llave del Laberinto* · **Materia:** Desarrollo de Videojuegos
**Integrante:** Diego Alejandro Franco Partida · **Fecha:** 9 de diciembre de 2026
**Motor:** Godot 4.7.2 · **Lenguaje:** GDScript

---

## 1. Objetivo y alcance

Se analizaron los **19 archivos GDScript** del proyecto (14 en `scripts/` y 5 en
`tests/`), con un total de **1 941 líneas** y **112 funciones**. El alcance
incluye el código de juego, la bitácora de auditoría, las pruebas end-to-end y
las herramientas de captura; quedan fuera los recursos binarios (audio,
tipografía y capturas) y los scripts de shell.

## 2. Herramientas

| Herramienta | Versión | Uso |
|---|---|---|
| `gdlint` (gdtoolkit) | 4.5.0 | Reglas de estilo, longitud de línea y buenas prácticas de GDScript |
| `gdformat` (gdtoolkit) | 4.5.0 | Formato automático y verificación de que no queden cambios pendientes |
| `tools/gd_metrics.py` | 1.0 | Métricas propias: LOC, funciones, complejidad ciclomática aproximada, anidamiento y deuda técnica |
| Godot headless | 4.7.2 | Importación de recursos y ejecución de la suite e2e (compilación real de los scripts) |
| `tools/test.sh` | — | 21 comprobaciones funcionales, incluidas las de la cadena de auditoría |

## 3. Cómo reproducirlo

```bash
# gdtoolkit (una vez)
python3 -m venv /tmp/docenv && /tmp/docenv/bin/pip install gdtoolkit

# análisis completo
GDLINT=/tmp/docenv/bin/gdlint \
GDFORMAT=/tmp/docenv/bin/gdformat \
PYTHON=/tmp/docenv/bin/python \
./tools/static_analysis.sh

# pruebas funcionales
GODOT=/ruta/a/godot ./tools/test.sh
```

Los resultados crudos quedan en `docs/analisis/` (`formato.txt`, `lint.txt`,
`METRICAS.md`, `metricas.json`).

## 4. Resultados

| Comprobación | Resultado |
|---|---|
| `gdformat --check scripts tests` | ✅ 19 archivos sin cambios pendientes |
| `gdlint scripts tests` | ✅ 0 problemas |
| Archivos analizados | 19 |
| Líneas totales / de código | 1 941 / 1 517 |
| Funciones | 112 |
| Complejidad ciclomática media | 2,7 |
| Complejidad máxima | 15 (`tests/demo.gd::_play`, bot de grabación) |
| Función más larga | 88 líneas (`tests/e2e.gd::_ready`, suite de pruebas) |
| Líneas de más de 100 caracteres | 0 |
| Espacios finales | 0 |

### 4.1 Archivos con más responsabilidad

| Archivo | LOC | Funciones | Cx media | Observación |
|---|---:|---:|---:|---|
| `scripts/game.gd` | 208 | 15 | 2,6 | Construye el nivel desde el mapa ASCII y monta la HUD |
| `scripts/audit_log.gd` | 195 | 12 | 2,8 | Bitácora, cadena SHA-256 y lectura de sesiones |
| `scripts/audit_viewer.gd` | 183 | 5 | 3,6 | Visor de trazabilidad (presentación, sin lógica de juego) |
| `scripts/game_state.gd` | 171 | 16 | 2,0 | Estado único de la partida y señales |
| `tests/demo.gd` | 146 | 8 | 5,6 | Bot de grabación: BFS y máquina de estados (código de herramienta) |

### 4.2 Funciones con mayor complejidad

| Archivo | Función | Líneas | Cx | Lectura |
|---|---|---:|---:|---|
| `tests/demo.gd` | `_play` | 39 | 15 | Máquina de estados del bot; no se distribuye en el juego |
| `tests/demo.gd` | `_bfs` | 27 | 13 | Búsqueda en anchura sobre la rejilla |
| `scripts/audit_viewer.gd` | `_refresh` | 64 | 12 | Mezcla lectura de eventos, formato de tabla y verificación |
| `scripts/game.gd` | `_build_level` | 42 | 8 | Recorrido del mapa y creación de nodos |
| `scripts/door.gd` | `_on_body_entered` | 12 | 7 | Abre la puerta o muestra el aviso de llave |

La complejidad del código de producción se mantiene baja (media 2,7). Los
valores altos están concentrados en **herramientas de prueba/grabación**, donde
la claridad del flujo secuencial pesa más que la reutilización. Aun así, se
documentan como candidatos a refactorización futura.

## 5. Hallazgos y correcciones aplicadas

| Hallazgo | Acción |
|---|---|
| 17 líneas superaban los 100 caracteres al iniciar la actividad | Se envolvieron y se ejecutó `gdformat`; hoy quedan **0** |
| 9 archivos no estaban normalizados con `gdformat` | Se aplicó formato a todo `scripts/` y `tests/` |
| La bitácora no tenía pruebas de integridad | Se añadieron 6 comprobaciones e2e, incluida la detección de un evento alterado |
| `ui_kit.gd` no aparecía en las métricas | El analizador ahora cuenta `static func` (5 funciones) |
| `print()` en pruebas | Se conservan: son la salida esperada de la suite y del fixture de auditoría |
| `TODO/FIXME` | No quedan marcas reales en el código de producción; el detector distingue mayúsculas para no confundir «todo» en español |

## 6. Limitaciones

- La complejidad es **aproximada** (cuenta palabras clave, no flujo real).
- No se ejecutó un analizador de tipos externo; la comprobación de tipos y
  señales la hace Godot al importar y al ejecutar la suite.
- No se midió cobertura de ramas; la suite es funcional (21 casos) y de
  integración, no unitaria con dobles.
- Las métricas de `tests/` no representan el esfuerzo de producción; se
  incluyen para vigilar el crecimiento de las herramientas.

## 7. Conclusión

El código parte de una base limpia tras la corrección de formato y longitud de
línea. No hay errores de lint ni de formato, la complejidad media es baja y las
funciones más complejas están aisladas en las herramientas de prueba. El
análisis es reproducible con `tools/static_analysis.sh` y queda versionado en
`docs/analisis/`.
