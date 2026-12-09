#!/usr/bin/env python3
"""Genera docs/presentacion/Actividad-3.pptx (16:9) desde el contenido del repo.

Uso: /tmp/docenv/bin/python tools/make_presentation.py
Requiere python-pptx y Pillow.
"""
from __future__ import annotations

from pathlib import Path

from PIL import Image
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "docs" / "presentacion" / "Actividad-3.pptx"
SHOTS = ROOT / "docs" / "screenshots"
EMPAQUE = ROOT / "docs" / "empaque"
AUDIT = ROOT / "docs" / "auditoria"

BG = RGBColor(0x0D, 0x0F, 0x16)
PANEL = RGBColor(0x15, 0x19, 0x25)
LINE = RGBColor(0x2F, 0x35, 0x47)
INK = RGBColor(0xF4, 0xF1, 0xE6)
DIM = RGBColor(0x9A, 0xA0, 0xB5)
GOLD = RGBColor(0xF2, 0xC1, 0x4E)
GREEN = RGBColor(0x7F, 0xD1, 0xAE)
RED = RGBColor(0xE5, 0x48, 0x4D)
BLUE = RGBColor(0x9F, 0xD0, 0xFF)

TITLE_FONT = "Press Start 2P"
BODY_FONT = "DejaVu Sans"

W = Inches(13.333)
H = Inches(7.5)


def bg(slide) -> None:
    shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, W, H)
    shape.fill.solid()
    shape.fill.fore_color.rgb = BG
    shape.line.fill.background()
    shape.shadow.inherit = False
    # reenviar al fondo
    sp = shape._element
    sp.getparent().remove(sp)
    slide.shapes._spTree.insert(2, sp)


def text(slide, content, left, top, width, height, size=14, color=INK, font=BODY_FONT,
         bold=False, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, spacing=1.0):
    box = slide.shapes.add_textbox(Inches(left), Inches(top), Inches(width), Inches(height))
    tf = box.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    tf.margin_left = 0
    tf.margin_right = 0
    tf.margin_top = 0
    tf.margin_bottom = 0
    lines = content if isinstance(content, list) else [content]
    for index, line in enumerate(lines):
        p = tf.paragraphs[0] if index == 0 else tf.add_paragraph()
        p.alignment = align
        p.space_after = Pt(4)
        p.line_spacing = spacing
        run = p.add_run()
        run.text = line
        run.font.name = font
        run.font.size = Pt(size)
        run.font.bold = bold
        run.font.color.rgb = color
    return box


def title(slide, text_value, subtitle=None, size=20):
    text(slide, text_value, 0.65, 0.42, 12.0, 0.75, size=size, color=GOLD, font=TITLE_FONT)
    if subtitle:
        text(slide, subtitle, 0.65, 1.05, 12.0, 0.4, size=12, color=DIM)
    line = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.65), Inches(1.42), Inches(12.0), Inches(0.02))
    line.fill.solid()
    line.fill.fore_color.rgb = LINE
    line.line.fill.background()


def footer(slide, number: int):
    text(slide, "La Llave del Laberinto · v1.0.0 · Actividad 3", 0.65, 7.05, 9.0, 0.25, size=8, color=DIM)
    text(slide, f"{number:02d}", 12.1, 7.05, 0.6, 0.25, size=8, color=DIM, align=PP_ALIGN.RIGHT)


def card(slide, left, top, width, height, heading, body, accent=GOLD, heading_size=11, body_size=10):
    shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left), Inches(top), Inches(width), Inches(height))
    shape.fill.solid()
    shape.fill.fore_color.rgb = PANEL
    shape.line.color.rgb = LINE
    shape.line.width = Pt(1)
    shape.adjustments[0] = 0.06
    text(slide, heading, left + 0.18, top + 0.16, width - 0.36, 0.3, size=heading_size, color=accent, font=TITLE_FONT)
    text(slide, body, left + 0.18, top + 0.55, width - 0.36, height - 0.65, size=body_size, color=INK, spacing=1.1)


def image_fit(slide, path: Path, left, top, max_w, max_h, border=True):
    with Image.open(path) as im:
        iw, ih = im.size
    scale = min(max_w / iw, max_h / ih)
    w, h = iw * scale, ih * scale
    x = left + (max_w - w) / 2
    y = top + (max_h - h) / 2
    if border:
        frame = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x - 0.03), Inches(y - 0.03), Inches(w + 0.06), Inches(h + 0.06))
        frame.fill.background()
        frame.line.color.rgb = GOLD
        frame.line.width = Pt(1.5)
    slide.shapes.add_picture(str(path), Inches(x), Inches(y), Inches(w), Inches(h))


def table(slide, data, left, top, width, col_widths, font_size=10, row_height=0.34):
    rows, cols = len(data), len(data[0])
    shape = slide.shapes.add_table(rows, cols, Inches(left), Inches(top), Inches(width), Inches(row_height * rows))
    table_obj = shape.table
    for index, value in enumerate(col_widths):
        table_obj.columns[index].width = Inches(value)
    for r, row in enumerate(data):
        table_obj.rows[r].height = Inches(row_height)
        for c, value in enumerate(row):
            cell = table_obj.cell(r, c)
            cell.fill.solid()
            cell.fill.fore_color.rgb = RGBColor(0x1B, 0x3A, 0x5C) if r == 0 else (
                PANEL if r % 2 else RGBColor(0x12, 0x15, 0x1F)
            )
            cell.margin_left = Inches(0.08)
            cell.margin_right = Inches(0.06)
            cell.margin_top = Inches(0.03)
            cell.margin_bottom = Inches(0.03)
            tf = cell.text_frame
            tf.word_wrap = True
            p = tf.paragraphs[0]
            p.alignment = PP_ALIGN.LEFT
            run = p.add_run()
            run.text = str(value)
            run.font.name = BODY_FONT
            run.font.size = Pt(font_size)
            run.font.bold = r == 0
            run.font.color.rgb = INK
    return table_obj


def new_deck() -> Presentation:
    prs = Presentation()
    prs.slide_width = W
    prs.slide_height = H
    return prs


def build() -> None:
    prs = new_deck()
    blank = prs.slide_layouts[6]

    # 1. Portada ------------------------------------------------------------
    s = prs.slides.add_slide(blank); bg(s)
    text(s, "LA LLAVE", 0.85, 1.55, 7.6, 1.0, size=44, color=GOLD, font=TITLE_FONT)
    text(s, "DEL LABERINTO", 0.85, 2.55, 7.4, 0.6, size=22, color=INK, font=TITLE_FONT)
    text(s, "v1.0.0  ·  ACTIVIDAD 3", 0.88, 3.35, 7.0, 0.35, size=13, color=GOLD, font=TITLE_FONT)
    text(s, "LIBERACIÓN Y DISTRIBUCIÓN", 0.88, 3.72, 7.0, 0.3, size=10, color=DIM, font=TITLE_FONT)
    text(s, "Diego Alejandro Franco Partida", 0.88, 4.55, 7.0, 0.35, size=17, color=INK)
    text(s, "UT Hermosillo · Desarrollo de Videojuegos", 0.88, 4.92, 7.0, 0.3, size=11, color=DIM)
    text(s, "Portafolio de evidencias · diciembre de 2026", 0.88, 5.24, 7.0, 0.3, size=11, color=DIM)
    frame = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(8.75), Inches(1.5), Inches(3.15), Inches(4.2))
    frame.fill.background(); frame.line.color.rgb = GOLD; frame.line.width = Pt(3)
    image_fit(s, ROOT / "assets" / "images" / "integrante.png", 8.86, 1.61, 2.93, 3.98, border=False)
    text(s, "github.com/diegouth/juego2", 0.88, 6.55, 7.0, 0.3, size=11, color=DIM)
    footer(s, 1)

    # 2. El juego -----------------------------------------------------------
    s = prs.slides.add_slide(blank); bg(s)
    title(s, "EL JUEGO EN 30 SEGUNDOS", "Dos laberintos, una llave y tres corazones")
    bullets = [
        "• Dos niveles construidos con mapas ASCII (levels/*.txt).",
        "• Recoge la llave, esquiva pinchos y enemigos, cruza la puerta.",
        "• Monedas +10, llave +50, puerta +100; una partida vale 460.",
        "• 3 corazones, 1,2 s de invulnerabilidad y récord persistente.",
        "• Teclado (WASD/flechas) y joystick táctil en Android.",
        "• Entrega: APK Android 7+ y build web con WebGL 2.",
    ]
    text(s, bullets, 0.7, 1.75, 5.4, 3.9, size=13, spacing=1.25)
    image_fit(s, SHOTS / "01-menu.png", 6.35, 1.75, 6.2, 1.75)
    image_fit(s, SHOTS / "02-nivel-1.png", 6.35, 3.65, 6.2, 1.75)
    image_fit(s, SHOTS / "05-creditos.png", 0.7, 5.55, 12.0, 1.35)
    footer(s, 2)

    # 3. Requisitos ---------------------------------------------------------
    s = prs.slides.add_slide(blank); bg(s)
    title(s, "REQUISITOS Y EVIDENCIA", "Actividad 3 + integración de las unidades 2 y 3")
    data = [
        ["Requisito", "Evidencia"],
        ["Instrucciones de descarga e instalación", "README, MANUAL.md y ficha de tienda"],
        ["Aplicación en medio de almacenamiento", "APK firmado + ZIP web en la Release v1.0.0"],
        ["Diseño de empaque", "Portada, banner, icono, ficha y hoja de contacto"],
        ["README con capturas", "6 capturas y 3 videos"],
        ["Release (tag) y cambios", "Tag v1.0.0 + RELEASE-v1.0.0.md"],
        ["Módulos SDD y Pull Requests", "docs/sdd/ M1–M4 y PRs #1–#6"],
        ["Análisis estático y carga", "gdtoolkit + k6 (docs/ANALISIS-ESTATICO.md, PRUEBAS-CARGA.md)"],
        ["Visores de trazabilidad y auditoría", "Visor en el juego + SQLite + tablero HTML"],
        ["Documento y presentación", "Portafolio DOCX/PDF + esta presentación"],
    ]
    table(s, data, 0.65, 1.7, 12.0, [4.5, 7.5], font_size=9.5, row_height=0.4)
    footer(s, 3)

    # 4. Planeación ---------------------------------------------------------
    s = prs.slides.add_slide(blank); bg(s)
    title(s, "PLANEACIÓN EJECUTADA", "Fases F0–F9, criterio de terminado y riesgos")
    phases = [
        ("F0", "Definición"), ("F1", "Núcleo"), ("F2", "Beta"), ("F3", "Video"),
        ("F4", "Puntaje"), ("F5", "SDD"), ("F6", "Auditoría"), ("F7", "Carga"),
        ("F8", "Release"), ("F9", "Documento"),
    ]
    for index, (code, name) in enumerate(phases):
        col = index % 5
        row = index // 5
        x = 0.7 + col * 2.45
        y = 1.75 + row * 1.65
        shape = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(y), Inches(2.2), Inches(1.25))
        shape.fill.solid(); shape.fill.fore_color.rgb = PANEL; shape.line.color.rgb = LINE
        text(s, code, x + 0.12, y + 0.12, 1.0, 0.3, size=14, color=GOLD, font=TITLE_FONT)
        text(s, name, x + 0.12, y + 0.5, 1.95, 0.4, size=11, color=INK)
        text(s, "OK", x + 1.65, y + 0.12, 0.45, 0.25, size=9, color=GREEN, bold=True)
    text(s, "Riesgos mitigados: templates/SDK verificados, bot de grabación con --fixed-fps 30, servidor con hilos y cadena de auditoría verificada en GDScript y Python.", 0.7, 5.25, 11.9, 0.8, size=11, color=DIM)
    card(s, 0.7, 6.0, 5.8, 0.75, "CRITERIO DE TERMINADO", "Compila · 21/21 e2e · lint limpio · spec + evidencia", body_size=9)
    card(s, 6.85, 6.0, 5.85, 0.75, "FECHA DE LIBERACIÓN", "9 de diciembre de 2026 · tag v1.0.0", body_size=9)
    footer(s, 4)

    # 5. Arquitectura -------------------------------------------------------
    s = prs.slides.add_slide(blank); bg(s)
    title(s, "ARQUITECTURA", "Estado único, señales y auditoría fuera del APK")
    boxes = [
        (0.7, 1.75, 3.4, 1.1, "GameState", "Autoload: vidas, llave, nivel, puntaje, récord y audio", BLUE),
        (0.7, 3.15, 3.4, 1.1, "AuditLog", "Autoload: sesión JSONL + cadena SHA-256", GOLD),
        (4.55, 1.75, 3.6, 1.1, "Game / Level", "Mapa ASCII, muros, objetos y HUD", GREEN),
        (4.55, 3.15, 3.6, 1.1, "Player / Enemies", "Movimiento, colisiones, daño e invulnerabilidad", INK),
        (8.6, 1.75, 3.9, 1.1, "UI / Pantallas", "Menú, HUD, fin, créditos y visor de auditoría", INK),
        (8.6, 3.15, 3.9, 1.1, "SQLite + HTML", "audit_db.py: sesiones, eventos, artefactos y commits", GOLD),
    ]
    for x, y, w, h, head, body, color in boxes:
        card(s, x, y, w, h, head, body, accent=color, heading_size=9, body_size=9)
    text(s, "→", 3.95, 2.0, 0.6, 0.4, size=22, color=GOLD)
    text(s, "→", 8.1, 2.0, 0.5, 0.4, size=22, color=GOLD)
    text(s, "↓", 3.95, 3.35, 0.5, 0.4, size=22, color=GOLD)
    text(s, "→", 8.18, 3.55, 0.4, 0.4, size=18, color=GOLD)
    text(s, "• La moneda no conoce la HUD: emite score_changed y la interfaz se redibuja.", 0.8, 4.85, 11.8, 0.4, size=12)
    text(s, "• El cambio de escena se difiere para no liberar cuerpos dentro de un callback de física.", 0.8, 5.25, 11.8, 0.4, size=12)
    text(s, "• El APK no incluye SQLite: el juego escribe JSONL y la herramienta de escritorio lo importa.", 0.8, 5.65, 11.8, 0.4, size=12)
    text(s, "• Misma fórmula de hash en GDScript y Python; verificación cruzada en cada release.", 0.8, 6.05, 11.8, 0.4, size=12)
    footer(s, 5)

    # 6. SDD ----------------------------------------------------------------
    s = prs.slides.add_slide(blank); bg(s)
    title(s, "MÓDULOS BAJO SDD", "Spec → plan → tareas → implementación → evidencia")
    mods = [
        (0.7, "M1 · NÚCLEO", "AC-01…AC-09\n15 casos e2e\nMenú, vidas y puerta", BLUE),
        (3.75, "M2 · PUNTAJE", "AC-10…AC-15\nMonedas, récord\nHUD por señales", GREEN),
        (6.8, "M3 · AUDITORÍA", "AC-16…AC-23\nJSONL + SHA-256\nVisor + SQLite", GOLD),
        (9.85, "M4 · DISTRIBUCIÓN", "AC-24…AC-32\nAPK + web + k6\nEmpaque y release", RED),
    ]
    for x, head, body, color in mods:
        card(s, x, 1.75, 2.75, 2.35, head, body, accent=color, heading_size=8.5, body_size=10)
    text(s, "EJEMPLO DE CRITERIO VERIFICABLE", 0.7, 4.45, 12.0, 0.35, size=10, color=GOLD, font=TITLE_FONT)
    text(s, "AC-19. Dado un evento alterado, cuando se verifica la cadena, entonces la comprobación falla.", 0.7, 4.85, 11.9, 0.4, size=14)
    text(s, "Verificación: tests/e2e.gd «la cadena detecta un evento alterado» → PASS", 0.7, 5.28, 11.9, 0.35, size=12, color=GREEN)
    text(s, "Cada módulo tiene spec, plan, tareas y evidencia en docs/sdd/. La spec es la fuente de verdad: si el código discrepa, se corrige el código o se actualiza la spec con justificación.", 0.7, 5.9, 11.9, 0.8, size=11, color=DIM)
    footer(s, 6)

    # 7. PRs y equipo -------------------------------------------------------
    s = prs.slides.add_slide(blank); bg(s)
    title(s, "PULL REQUESTS Y EQUIPO", "Cada aportación entra por rama feature/* y merge --no-ff")
    data = [
        ["PR", "Rama", "Aportación"],
        ["#1", "feature/nucleo-jugable", "Menú, jugador, llave, puerta, pinchos, enemigos y vidas"],
        ["#2", "feature/creditos-y-release", "Créditos, audio, e2e y export Android"],
        ["#3", "feature/video-y-reporte", "Video de demo, capturas y reporte"],
        ["#4", "fix/readme-enlaces", "Enlaces y nombres del equipo"],
        ["#5", "feature/puntaje-y-monedas", "Monedas, puntaje, récord, manual y pruebas"],
        ["#6", "feature/actividad-3-liberacion", "SDD, auditoría, análisis, k6, empaque y release"],
    ]
    table(s, data, 0.65, 1.7, 8.3, [0.7, 3.1, 4.5], font_size=8.5, row_height=0.42)
    card(s, 9.25, 1.7, 3.4, 3.5, "EQUIPO", "Diego Alejandro\nFranco Partida\n\nProgramación, niveles,\narte, audio, auditoría,\npruebas y documentación.\n\nEquipo de 1 persona:\ncada PR tiene revisión\npropia y merge --no-ff.", accent=GOLD, heading_size=10, body_size=10)
    text(s, "Resultado: historial lineal por PR, release v1.0.0 y trazabilidad de commits en SQLite.", 0.7, 5.55, 11.9, 0.4, size=12)
    footer(s, 7)

    # 8. Análisis estático --------------------------------------------------
    s = prs.slides.add_slide(blank); bg(s)
    title(s, "ANÁLISIS DE CÓDIGO ESTÁTICO", "gdtoolkit 4.5.0 + analizador propio")
    kpis = [
        ("19", "archivos GDScript"), ("1 941", "líneas"), ("112", "funciones"),
        ("2,7", "complejidad media"), ("0", "problemas gdlint"), ("0", "cambios gdformat"),
    ]
    for index, (value, label) in enumerate(kpis):
        x = 0.65 + (index % 3) * 4.1
        y = 1.7 + (index // 3) * 1.55
        card(s, x, y, 3.8, 1.25, value, label, accent=GOLD if index < 3 else GREEN, heading_size=20, body_size=9)
    text(s, "Hallazgos y correcciones", 0.7, 5.0, 6.0, 0.3, size=12, color=GOLD, bold=True)
    text(s, [
        "• Se normalizaron 12 archivos con gdformat y se eliminaron 17 líneas >100.",
        "• Las funciones más complejas están en el bot de grabación y la suite, no en producción.",
        "• Se corrigió el analizador para contar static func y distinguir TODO de «todo».",
    ], 0.7, 5.35, 11.9, 1.2, size=10.5, spacing=1.1)
    footer(s, 8)

    # 9. Carga k6 -----------------------------------------------------------
    s = prs.slides.add_slide(blank); bg(s)
    title(s, "PRUEBAS DE CARGA CON K6", "Versión web servida con COOP/COEP · localhost")
    kpis = [("33", "VUs máximas"), ("3 582", "checks"), ("100 %", "checks OK"), ("0 %", "errores"), ("1,6 ms", "p95 assets"), ("81,45 ms", "p95 WASM")]
    for index, (value, label) in enumerate(kpis):
        x = 0.65 + (index % 3) * 4.1
        y = 1.7 + (index // 3) * 1.55
        card(s, x, y, 3.8, 1.25, value, label, accent=GREEN if index % 2 else GOLD, heading_size=20, body_size=9)
    text(s, "Umbrales: http_req_failed < 1 % · p95 assets < 500 ms · p95 WASM < 5 000 ms · checks > 99 %. Todos se superaron.", 0.7, 4.95, 11.9, 0.4, size=11)
    text(s, "Lectura: el cuello es la descarga inicial del runtime (38 MB), no HTML/JS/PCK. En producción: CDN, Brotli/gzip y caché immutable. El servidor Python es solo para desarrollo.", 0.7, 5.4, 11.9, 0.8, size=11, color=DIM)
    footer(s, 9)

    # 10. Auditoría diseño --------------------------------------------------
    s = prs.slides.add_slide(blank); bg(s)
    title(s, "AUDITORÍA: DISEÑO", "Bitácora append-only, cadena SHA-256 y dos visores")
    steps = [
        (0.7, "1 · JUEGO", "Cada evento se escribe\nen user://audit/session-*.jsonl"),
        (4.35, "2 · CADENA", "hash_i = SHA256(prev +\npayload del evento)"),
        (8.0, "3 · SQLITE", "audit_db.py importa\na sessions · events\nartifacts · commits"),
        (10.9, "4 · VISORES", "Menú → Registro\ny tablero HTML"),
    ]
    for x, head, body in steps:
        card(s, x, 1.7, 2.25 if x < 10.5 else 1.75, 1.7, head, body, accent=GOLD, heading_size=8, body_size=9)
    text(s, "prev_0 = 64 ceros · prev_i = hash_{i-1} · si se altera o borra un evento, la cadena falla", 0.7, 3.65, 11.9, 0.35, size=11, color=DIM)
    code = [
        "hash_i = SHA256(seq | ts | session | event | level",
        "                | score | hearts | detail | prev)",
    ]
    text(s, code, 0.7, 4.2, 11.9, 0.8, size=12, color=BLUE)
    text(s, "Misma fórmula en GDScript y Python · 6 pruebas e2e · prueba de alteración · 4 sesiones / 43 eventos verificados", 0.7, 5.25, 11.9, 0.4, size=11, color=GREEN)
    text(s, "La cadena detecta alteraciones, no las impide. Para inmutabilidad real: firma digital o envío a servidor (trabajo futuro).", 0.7, 5.7, 11.9, 0.4, size=10, color=DIM)
    footer(s, 10)

    # 11. Visor en el juego -------------------------------------------------
    s = prs.slides.add_slide(blank); bg(s)
    title(s, "AUDITORÍA: VISOR EN EL JUEGO", "Menú → Registro")
    image_fit(s, SHOTS / "06-auditoria.png", 0.7, 1.7, 8.2, 4.7)
    text(s, [
        "• Sesión y archivo JSONL.",
        "• Estado de la cadena: VERIFICADA / ALTERADA.",
        "• Número de eventos y últimos 24.",
        "• Tabla: seq, hora, evento, nivel, puntos y vidas.",
        "• Botones Actualizar y Volver.",
    ], 9.2, 1.9, 3.5, 3.2, size=11, spacing=1.2)
    text(s, "Sin conexión, sin plugins: solo GDScript + JSON.", 9.2, 5.4, 3.5, 0.5, size=10, color=DIM)
    footer(s, 11)

    # 12. Tablero SQLite ----------------------------------------------------
    s = prs.slides.add_slide(blank); bg(s)
    title(s, "AUDITORÍA: TABLERO SQLITE", "Sesiones, eventos, artefactos, commits y checks")
    image_fit(s, ROOT / "docs" / "presentacion" / "visor-top.png", 0.6, 1.65, 8.5, 4.95)
    text(s, [
        "• 4 sesiones y 43 eventos.",
        "• 4/4 cadenas verificadas.",
        "• Artefactos con SHA-256.",
        "• Trazabilidad de commits y tags.",
        "• Filtro por evento o texto en JS.",
        "• Visor autocontenido (sin CDN).",
    ], 9.35, 1.9, 3.4, 3.2, size=11, spacing=1.2)
    text(s, "python3 tools/audit_db.py --verify", 9.35, 5.45, 3.4, 0.3, size=9, color=GOLD)
    footer(s, 12)

    # 13. Distribución ------------------------------------------------------
    s = prs.slides.add_slide(blank); bg(s)
    title(s, "LIBERACIÓN Y DISTRIBUCIÓN", "APK firmado + build web + empaque")
    data = [
        ["Artefacto", "Tamaño", "SHA-256"],
        ["APK Android v1.0.0", "51 MB", "4faa35b1…6e3e2ea5"],
        ["Web v1.0.0 (ZIP)", "11 MB", "23084a67…cb2b514"],
        ["Portada / banner / icono", "22 / 85 / 6 KB", "docs/empaque/"],
    ]
    table(s, data, 0.65, 1.7, 7.6, [3.1, 1.5, 3.0], font_size=9, row_height=0.42)
    text(s, "Android 7.0+ (API 24) · arm64-v8a / x86_64 · sin permisos · versionCode 3", 0.7, 3.55, 7.5, 0.4, size=10, color=DIM)
    text(s, "Instalar: descargar APK → permitir origen desconocido → Instalar → abrir.", 0.7, 3.95, 7.5, 0.4, size=10)
    text(s, "Web: descomprimir → ./tools/serve_web.sh → http://localhost:8060/", 0.7, 4.35, 7.5, 0.4, size=10)
    text(s, "Tag v1.0.0 + notas de release + README + manual + ficha de tienda.", 0.7, 4.75, 7.5, 0.4, size=10, color=GREEN)
    image_fit(s, EMPAQUE / "icono-512.png", 8.6, 1.6, 1.75, 1.75, border=False)
    image_fit(s, EMPAQUE / "banner-1024x500.png", 8.6, 3.6, 4.0, 1.95)
    text(s, "Portada, banner, icono y ficha en docs/empaque/", 8.6, 5.75, 4.0, 0.3, size=9, color=DIM)
    footer(s, 13)

    # 14. Cambios -----------------------------------------------------------
    s = prs.slides.add_slide(blank); bg(s)
    title(s, "CAMBIOS DESDE v0.3-beta", "Lo que añade la versión final")
    changes = [
        ("DISTRIBUCIÓN", "Versión 1.0.0, APK firmado, web, servidor con hilos y empaque."),
        ("AUDITORÍA", "JSONL, SHA-256, visor en el juego, SQLite y tablero HTML."),
        ("CALIDAD", "21/21 e2e, gdlint/gdformat limpios, métricas y k6."),
        ("DOCUMENTACIÓN", "Specs SDD, planeación, manual, release notes y README."),
        ("EVIDENCIAS", "Créditos con foto, video general, partida completa y clip."),
        ("EQUIPO", "Reparto de aportaciones y PRs #1–#6 con merge --no-ff."),
    ]
    for index, (head, body) in enumerate(changes):
        x = 0.7 + (index % 2) * 6.1
        y = 1.7 + (index // 2) * 1.55
        card(s, x, y, 5.8, 1.25, head, body, accent=GOLD, heading_size=9, body_size=10)
    text(s, "Detalle: docs/RELEASE-v1.0.0.md", 0.7, 6.5, 11.9, 0.3, size=10, color=DIM)
    footer(s, 14)

    # 15. Evidencias --------------------------------------------------------
    s = prs.slides.add_slide(blank); bg(s)
    title(s, "EVIDENCIAS AUDIOVISUALES", "Créditos con foto, partida completa y clip individual")
    image_fit(s, SHOTS / "05-creditos.png", 0.6, 1.7, 6.0, 3.4)
    image_fit(s, EMPAQUE / "capturas-contacto.png", 6.85, 1.7, 5.9, 3.4)
    text(s, "Video general del equipo · 2:23", 0.7, 5.3, 5.8, 0.3, size=11, color=GOLD)
    text(s, "docs/video/equipo-v1.0.0.mp4", 0.7, 5.62, 5.8, 0.3, size=10, color=DIM)
    text(s, "Partida completa · 2:13", 6.9, 5.3, 5.8, 0.3, size=11, color=GOLD)
    text(s, "docs/video/demo-v1.0.0.mp4", 6.9, 5.62, 5.8, 0.3, size=10, color=DIM)
    text(s, "Clip individual · 0:50 · docs/video/individual-diego.mp4", 0.7, 6.1, 11.9, 0.3, size=10, color=DIM)
    footer(s, 15)

    # 16. Cierre ------------------------------------------------------------
    s = prs.slides.add_slide(blank); bg(s)
    text(s, "21/21", 0.8, 1.45, 3.7, 0.8, size=30, color=GREEN, font=TITLE_FONT)
    text(s, "pruebas e2e", 0.85, 2.2, 3.7, 0.3, size=10, color=DIM)
    text(s, "0 %", 4.7, 1.45, 3.7, 0.8, size=30, color=GREEN, font=TITLE_FONT)
    text(s, "errores en k6", 4.75, 2.2, 3.7, 0.3, size=10, color=DIM)
    text(s, "43", 8.6, 1.45, 3.7, 0.8, size=30, color=GREEN, font=TITLE_FONT)
    text(s, "eventos auditados", 8.65, 2.2, 3.7, 0.3, size=10, color=DIM)
    text(s, "CONCLUSIONES", 0.85, 3.0, 11.0, 0.5, size=18, color=GOLD, font=TITLE_FONT)
    text(s, [
        "• v1.0.0 es instalable (APK) y ejecutable en navegador (web).",
        "• Planeación, SDD, PRs, análisis estático, k6 y auditoría con evidencia verificable.",
        "• Base sólida para el siguiente nivel: proyectiles, más mapas y firma de release.",
    ], 0.85, 3.65, 11.5, 1.5, size=13, spacing=1.2)
    text(s, "GRACIAS", 0.85, 5.6, 5.0, 0.5, size=22, color=GOLD, font=TITLE_FONT)
    text(s, "github.com/diegouth/juego2 · Release v1.0.0", 0.85, 6.2, 8.0, 0.3, size=11, color=DIM)
    image_fit(s, ROOT / "assets" / "images" / "integrante.png", 9.6, 3.0, 2.2, 2.9, border=True)
    footer(s, 16)

    prs.save(OUT)
    print(f"PPTX: {OUT}")


if __name__ == "__main__":
    build()
