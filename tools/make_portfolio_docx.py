#!/usr/bin/env python3
"""Genera docs/Portafolio-Actividad-3.docx desde docs/PORTAFOLIO-ACT3.md.

Uso:  /tmp/docenv/bin/python tools/make_portfolio_docx.py
Requiere python-docx, Pillow y las imágenes en docs/.
"""
from pathlib import Path

from md_to_docx import parse

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "docs" / "PORTAFOLIO-ACT3.md"
OUT = ROOT / "docs" / "Portafolio-Actividad-3.docx"

if __name__ == "__main__":
    parse(SRC, OUT)
