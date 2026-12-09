#!/usr/bin/env python3
"""Convierte un Markdown sencillo (el portafolio) a DOCX con python-docx.

Soporta títulos, párrafos, tablas, listas, bloques de código, citas, imágenes,
enlaces, negritas, cursivas y código en línea. Está pensado para los documentos
de este repositorio, no como conversor general de Markdown.
"""
from __future__ import annotations

import argparse
import re
from pathlib import Path

from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor
from PIL import Image

AZUL = RGBColor(0x1B, 0x3A, 0x5C)
ORO = RGBColor(0xB8, 0x6B, 0x00)
GRIS = RGBColor(0x44, 0x4A, 0x52)
VERDE = RGBColor(0x1F, 0x6B, 0x3A)
EMOJI = re.compile("[\U0001F000-\U0001FAFF\u2600-\u27BF\uFE0F]")
INLINE = re.compile(r"(\*\*.+?\*\*|`[^`]+`|\[[^\]]+\]\([^)]+\)|<https?://[^>]+>|\*[^*]+\*)")


def clean(text: str) -> str:
    text = text.replace("✅", "OK").replace("🟡", "~").replace("❌", "X")
    text = EMOJI.sub("", text)
    return text.replace("→", "->").replace("←", "<-").strip()


def clean_heading(text: str) -> str:
    text = re.sub(r"`([^`]+)`", r"\1", text)
    text = text.replace("**", "").replace("*", "")
    return clean(text)


def shade(cell, color: str) -> None:
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), color)
    tc_pr.append(shd)


def shade_par(par, color: str) -> None:
    p_pr = par._p.get_or_add_pPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), color)
    p_pr.append(shd)


def bottom_border(par) -> None:
    p_pr = par._p.get_or_add_pPr()
    borders = OxmlElement("w:pBdr")
    bottom = OxmlElement("w:bottom")
    bottom.set(qn("w:val"), "single")
    bottom.set(qn("w:sz"), "6")
    bottom.set(qn("w:space"), "1")
    bottom.set(qn("w:color"), "C8CDD4")
    borders.append(bottom)
    p_pr.append(borders)


def add_hyperlink(paragraph, text: str, url: str) -> None:
    part = paragraph.part
    r_id = part.relate_to(url, "http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink", is_external=True)
    hyperlink = OxmlElement("w:hyperlink")
    hyperlink.set(qn("r:id"), r_id)
    new_run = OxmlElement("w:r")
    r_pr = OxmlElement("w:rPr")
    color = OxmlElement("w:color")
    color.set(qn("w:val"), "1B3A5C")
    r_pr.append(color)
    underline = OxmlElement("w:u")
    underline.set(qn("w:val"), "single")
    r_pr.append(underline)
    new_run.append(r_pr)
    text_el = OxmlElement("w:t")
    text_el.set(qn("xml:space"), "preserve")
    text_el.text = text
    new_run.append(text_el)
    hyperlink.append(new_run)
    paragraph._p.append(hyperlink)


def add_inline(paragraph, text: str, size: float | None = None, color: RGBColor | None = None) -> None:
    text = clean(text)
    for token in INLINE.split(text):
        if not token:
            continue
        if token.startswith("**") and token.endswith("**") and len(token) > 4:
            run = paragraph.add_run(token[2:-2])
            run.bold = True
        elif token.startswith("`") and token.endswith("`") and len(token) > 2:
            run = paragraph.add_run(token[1:-1])
            run.font.name = "Consolas"
            run.font.size = Pt((size or 10.5) - 1.5)
            run.font.color.rgb = RGBColor(0x9C, 0x1F, 0x1F)
        elif token.startswith("[") and "](" in token and token.endswith(")"):
            label, url = token[1:-1].split("](", 1)
            add_hyperlink(paragraph, clean(label).replace("`", "").replace("**", ""), url)
            continue
        elif token.startswith("<http") and token.endswith(">"):
            add_hyperlink(paragraph, token[1:-1], token[1:-1])
            continue
        elif token.startswith("*") and token.endswith("*") and len(token) > 2:
            run = paragraph.add_run(token[1:-1])
            run.italic = True
        else:
            run = paragraph.add_run(token)
        if size:
            run.font.size = Pt(size)
        if color:
            run.font.color.rgb = color


def add_image(doc, path: Path, alt: str, max_cm: float = 16.5) -> None:
    if not path.exists():
        doc.add_paragraph(f"[Imagen no encontrada: {path}]")
        return
    with Image.open(path) as im:
        width, height = im.size
    width_cm = max_cm
    height_cm = width_cm * height / width
    if height_cm > 21.5:
        height_cm = 21.5
        width_cm = height_cm * width / height
    doc.add_picture(str(path), width=Cm(width_cm))
    doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER
    if alt:
        caption = doc.add_paragraph()
        caption.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = caption.add_run(clean(alt))
        run.italic = True
        run.font.size = Pt(9)
        run.font.color.rgb = GRIS


def add_code(doc, lines: list[str]) -> None:
    par = doc.add_paragraph()
    par.style = doc.styles["No Spacing"]
    par.paragraph_format.left_indent = Cm(0.5)
    par.paragraph_format.space_before = Pt(4)
    par.paragraph_format.space_after = Pt(8)
    shade_par(par, "F3F4F6")
    for index, line in enumerate(lines):
        run = par.add_run(line)
        run.font.name = "Consolas"
        run.font.size = Pt(8)
        if index < len(lines) - 1:
            run.add_break(WD_BREAK.LINE)


def add_table(doc, rows: list[list[str]]) -> None:
    if not rows:
        return
    cols = max(len(row) for row in rows)
    table = doc.add_table(rows=len(rows), cols=cols)
    table.style = "Table Grid"
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = True
    for row_index, row in enumerate(rows):
        for col_index in range(cols):
            cell = table.cell(row_index, col_index)
            text = clean(row[col_index]) if col_index < len(row) else ""
            cell.text = ""
            par = cell.paragraphs[0]
            par.paragraph_format.space_after = Pt(1)
            if row_index == 0:
                run = par.add_run(text.replace("**", ""))
                run.bold = True
                run.font.size = Pt(9)
                run.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
                shade(cell, "1B3A5C")
            else:
                add_inline(par, text, size=9)
    doc.add_paragraph().paragraph_format.space_after = Pt(2)


def add_page_number(par) -> None:
    run = par.add_run()
    fld_begin = OxmlElement("w:fldChar")
    fld_begin.set(qn("w:fldCharType"), "begin")
    instr = OxmlElement("w:instrText")
    instr.set(qn("xml:space"), "preserve")
    instr.text = "PAGE"
    fld_end = OxmlElement("w:fldChar")
    fld_end.set(qn("w:fldCharType"), "end")
    run._r.append(fld_begin)
    run._r.append(instr)
    run._r.append(fld_end)


def parse(markdown: Path, out: Path) -> None:
    lines = markdown.read_text(encoding="utf-8").splitlines()
    doc = Document()
    section = doc.sections[0]
    section.page_width = Cm(21)
    section.page_height = Cm(29.7)
    section.top_margin = Cm(1.8)
    section.bottom_margin = Cm(1.8)
    section.left_margin = Cm(2.0)
    section.right_margin = Cm(2.0)

    styles = doc.styles
    normal = styles["Normal"]
    normal.font.name = "Calibri"
    normal.font.size = Pt(10.5)
    normal.paragraph_format.space_after = Pt(5)
    normal.paragraph_format.line_spacing = 1.12

    for name, size, color in (("Heading 1", 24, AZUL), ("Heading 2", 16, AZUL), ("Heading 3", 13, ORO)):
        style = styles[name]
        style.font.name = "Calibri"
        style.font.size = Pt(size)
        style.font.color.rgb = color
        style.paragraph_format.space_before = Pt(14 if name != "Heading 1" else 0)
        style.paragraph_format.space_after = Pt(6)

    header = section.header.paragraphs[0]
    header.text = "Portafolio de evidencias · La Llave del Laberinto v1.0.0"
    header.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    for run in header.runs:
        run.font.size = Pt(8)
        run.font.color.rgb = GRIS
    footer = section.footer.paragraphs[0]
    footer.alignment = WD_ALIGN_PARAGRAPH.CENTER
    add_page_number(footer)
    for run in footer.runs:
        run.font.size = Pt(8)
        run.font.color.rgb = GRIS

    index = 0
    first_heading = True
    h2_seen = 0
    while index < len(lines):
        raw = lines[index]
        line = raw.rstrip()
        stripped = line.strip()

        if not stripped:
            index += 1
            continue

        if stripped == "---":
            par = doc.add_paragraph()
            bottom_border(par)
            index += 1
            continue

        if stripped.startswith("```"):
            block: list[str] = []
            index += 1
            while index < len(lines) and not lines[index].strip().startswith("```"):
                block.append(lines[index])
                index += 1
            index += 1
            add_code(doc, block)
            continue

        image = re.match(r"!\[([^\]]*)\]\(([^)]+)\)", stripped)
        if image:
            alt, src = image.groups()
            add_image(doc, (markdown.parent / src).resolve(), alt)
            index += 1
            continue

        heading = re.match(r"^(#{1,4})\s+(.*)$", stripped)
        if heading:
            level = len(heading.group(1))
            text = clean_heading(heading.group(2))
            if level == 2:
                h2_seen += 1
                if h2_seen > 1:
                    doc.add_page_break()
            if level == 1 and not first_heading:
                doc.add_page_break()
            par = doc.add_heading(text, level=min(level, 4))
            if level == 1:
                par.alignment = WD_ALIGN_PARAGRAPH.CENTER
            first_heading = False
            index += 1
            continue

        if stripped.startswith("|") and index + 1 < len(lines) and re.match(r"^\|?[\s:\-|]+\|?$", lines[index + 1].strip()):
            table_rows: list[list[str]] = []
            while index < len(lines) and lines[index].strip().startswith("|"):
                row = lines[index].strip().strip("|")
                cells = [cell.strip() for cell in row.split("|")]
                if not re.match(r"^[\s:\-]+$", "".join(cells)):
                    table_rows.append(cells)
                index += 1
            add_table(doc, table_rows)
            continue

        if stripped.startswith(">"):
            par = doc.add_paragraph()
            par.paragraph_format.left_indent = Cm(1)
            par.paragraph_format.right_indent = Cm(1)
            add_inline(par, stripped[1:].strip(), size=10, color=GRIS)
            par.runs[-1].italic = True if par.runs else False
            index += 1
            continue

        bullet = re.match(r"^(\s*)[-*]\s+(.*)$", line)
        if bullet:
            indent = len(bullet.group(1)) // 2
            style = "List Bullet 2" if indent else "List Bullet"
            par = doc.add_paragraph(style=style)
            par.paragraph_format.space_after = Pt(2)
            add_inline(par, bullet.group(2))
            index += 1
            continue

        numbered = re.match(r"^\s*\d+\.\s+(.*)$", line)
        if numbered:
            par = doc.add_paragraph(style="List Number")
            par.paragraph_format.space_after = Pt(2)
            add_inline(par, numbered.group(1))
            index += 1
            continue

        paragraph_lines = [stripped]
        index += 1
        while index < len(lines):
            nxt = lines[index].strip()
            if not nxt or nxt.startswith(("#", "|", "```", ">", "- ", "* ", "---")) or re.match(r"^\d+\.\s", nxt) or re.match(r"!\[[^\]]*\]\(", nxt):
                break
            paragraph_lines.append(nxt)
            index += 1
        par = doc.add_paragraph()
        add_inline(par, " ".join(paragraph_lines))

    doc.save(out)
    print(f"DOCX: {out}")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("markdown", type=Path)
    parser.add_argument("out", type=Path)
    args = parser.parse_args()
    parse(args.markdown.resolve(), args.out.resolve())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
