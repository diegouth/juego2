# 🗓️ Planeación ejecutada — Actividad 3: Liberación y Distribución

**Proyecto:** *La Llave del Laberinto* `v1.0.0`
**Integrante:** Diego Alejandro Franco Partida
**Profesor:** Ivan Rogelio Chenoweth Chenoweth
**Periodo:** 4 de noviembre – 9 de diciembre de 2026
**Entrega:** 9 de diciembre de 2026

---

## 1. Objetivo de la entrega

Cerrar el ciclo del proyecto: pasar de una beta jugable a una **versión
liberada y distribuible** (APK + web), integrando los entregables de las
unidades 2 y 3 en un solo portafolio:

1. Planeación ejecutada.
2. Módulos bajo SDD y Pull Requests.
3. Análisis estático y pruebas de carga.
4. Trazabilidad y auditoría en base de datos.
5. Documento formal, presentación y videos.

## 2. Alcance y criterio de terminado (Definition of Done)

Una tarea se considera terminada cuando:

- El código compila/importa sin errores y `./tools/test.sh` pasa completo.
- `gdlint` y `gdformat --check` están limpios.
- La funcionalidad tiene criterio de aceptación en una spec SDD.
- Está integrada por Pull Request con merge `--no-ff`.
- Tiene evidencia (captura, prueba, video o reporte).
- La documentación de usuario está actualizada.

## 3. Fases y cronograma

| Fase | Fechas | Entregable | Estado |
|---|---|---|---|
| **F0. Definición** | 4–6 nov | Requisitos de la Actividad 3, alcance y criterios | ✅ |
| **F1. Núcleo jugable** | 7–14 nov | Menú, niveles, llave, puerta, vidas, HUD | ✅ (PR #1) |
| **F2. Créditos y release beta** | 15–21 nov | Créditos, audio, pruebas e2e, APK `v0.2-alpha` | ✅ (PR #2) |
| **F3. Video y reporte** | 22–25 nov | Video demo, capturas, reporte Actividad 2 | ✅ (PR #3, #4) |
| **F4. Puntaje y manual** | 26–30 nov | Monedas, récord, manual y pruebas de beta | ✅ (PR #5) |
| **F5. SDD y análisis** | 1–4 dic | Specs M1–M4, gdtoolkit, métricas | ✅ (PR #6) |
| **F6. Auditoría** | 3–6 dic | Bitácora SHA-256, visor, SQLite y tablero | ✅ (PR #6) |
| **F7. Carga y empaque** | 6–8 dic | k6, APK/web `v1.0.0`, portada y ficha | ✅ (PR #6) |
| **F8. Liberación** | 8–9 dic | Tag `v1.0.0`, release notes, README, videos | ✅ |
| **F9. Documento y presentación** | 9 dic | Portafolio DOCX/PDF, presentación PPTX/PDF | ✅ |

## 4. Desglose de trabajo (WBS)

| ID | Paquete | Responsable | Evidencia |
|---|---|---|---|
| 1.1 | Especificaciones SDD M1–M4 | Diego | `docs/sdd/` |
| 1.2 | Instrumentación de auditoría | Diego | `scripts/audit_log.gd` |
| 1.3 | Visor de auditoría en el juego | Diego | `scenes/audit.tscn` |
| 1.4 | Importador SQLite + visor HTML | Diego | `tools/audit_db.py` |
| 1.5 | Análisis estático | Diego | `docs/ANALISIS-ESTATICO.md` |
| 1.6 | Pruebas de carga k6 | Diego | `docs/PRUEBAS-CARGA.md` |
| 1.7 | APK Android y build web | Diego | `build/` |
| 1.8 | Empaque y ficha de tienda | Diego | `docs/empaque/` |
| 1.9 | README, manual y release notes | Diego | `README.md`, `docs/RELEASE-v1.0.0.md` |
| 1.10 | Videos (general e individual) | Diego | `docs/video/` |
| 1.11 | Portafolio y presentación | Diego | `docs/Portafolio-Actividad-3.docx/.pdf`, `docs/presentacion/` |

## 5. Integración Unidad 2 + Unidad 3

| Requisito del profesor | Cómo se cumple |
|---|---|
| Ejecutar la planeación establecida | Este documento + fases F0–F9 y estado |
| Módulos bajo esquema SDD | `docs/sdd/` con M1–M4 (spec, plan, tareas, evidencia) |
| Pull Requests de cada integrante | PRs #1–#6 (equipo de 1: Diego) |
| Análisis de código estático | `docs/ANALISIS-ESTATICO.md`, `docs/analisis/` |
| Pruebas de carga (K6/JMeter) | `docs/PRUEBAS-CARGA.md`, `tests/load/k6-web.js` |
| Visores de trazabilidad y auditoría en BD | `docs/AUDITORIA.md`, `docs/auditoria/visor.html`, visor en el juego |
| Documento formal | `docs/Portafolio-Actividad-3.docx` y PDF |
| Presentación o video con aportaciones | `docs/presentacion/` + `docs/video/equipo-v1.0.0.mp4` |

## 6. Riesgos y mitigación

| Riesgo | Probabilidad | Impacto | Mitigación | Estado |
|---|---|---|---|---|
| El APK no compila por templates/SDK | Media | Alto | Verificar Godot 4.7.2, JDK 17 y SDK 35 antes de la fecha | ✅ resuelto |
| El bot de grabación se atasca en el nivel 2 | Media | Medio | Grabar con `--fixed-fps 30`; conservar video previo como respaldo | ✅ |
| El servidor web de desarrollo no soporta concurrencia | Media | Medio | `ThreadingHTTPServer` y prueba k6 | ✅ |
| La cadena de auditoría se implementa distinto en GDScript y Python | Baja | Alto | Misma fórmula, verificación cruzada y prueba de alteración | ✅ |
| Falta de tiempo para el documento formal | Media | Alto | Generación desde Markdown con `tools/make_portfolio_docx.py` | ✅ |
| El equipo es de una persona | Alta | Bajo | Se documenta el reparto y cada PR tiene revisión propia | ✅ |

## 7. Reparto de aportaciones

| Integrante | Aportaciones | PRs |
|---|---|---|
| **Diego Alejandro Franco Partida** | Núcleo jugable, niveles, arte, audio, puntaje, auditoría, análisis estático, pruebas de carga, empaque, documentación y videos | #1, #2, #3, #4, #5, #6 |

## 8. Seguimiento

- Tablero de tareas: issues y PRs del repositorio.
- Estado de calidad: `./tools/test.sh` (21/21), `gdlint` (0), k6 (0 % errores).
- Fecha de liberación: **9 de diciembre de 2026**.
