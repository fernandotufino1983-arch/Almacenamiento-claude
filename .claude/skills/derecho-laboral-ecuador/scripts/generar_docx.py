#!/usr/bin/env python3
"""Convierte un escrito en Markdown a Word con el formato del estudio.

Formato: logo de Jurix Global en el encabezado de cada página, letra Bookman Old
Style 11, párrafos justificados, títulos y subtítulos en negrita y color negro.

Uso: python3 generar_docx.py escrito.md SALIDA.docx [--subtitulos "Prueba documental" ...]
Requiere pandoc y python-docx.
"""

import argparse
import subprocess
from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

FUENTE = "Bookman Old Style"
LOGO = Path(__file__).resolve().parent.parent / "assets" / "logo-jurix-global.png"
PIE = [
    "legal@tufinoconsultores.com  |  www.jurixglobal.oddo.com",
    "(593) 098 780 4294 / 098 999 6634  |  Parque Empresarial NEXUS",
]
SUBTITULOS = {"Prueba documental", "Prueba testimonial", "Exhibición", "Prueba pericial",
              "Declaración de parte", "Inspección judicial"}


def fijar_fuente(elemento):
    rpr = elemento.get_or_add_rPr()
    rf = rpr.find(qn("w:rFonts"))
    if rf is None:
        rf = rpr.makeelement(qn("w:rFonts"), {})
        rpr.insert(0, rf)
    for k in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
        rf.set(qn(k), FUENTE)
    for k in ("w:asciiTheme", "w:hAnsiTheme", "w:cstheme", "w:eastAsiaTheme"):
        rf.attrib.pop(qn(k), None)


def parrafos(doc):
    yield from doc.paragraphs
    for t in doc.tables:
        for fila in t.rows:
            for celda in fila.cells:
                yield from celda.paragraphs


def formatear(ruta, subtitulos):
    doc = Document(ruta)
    for st in doc.styles:
        try:
            st.font.name = FUENTE
            st.font.size = Pt(11)
            fijar_fuente(st.element)
            if st.name.startswith("Heading"):
                st.font.bold = True
                st.font.color.rgb = RGBColor(0, 0, 0)
        except Exception:
            pass
    for i, p in enumerate(parrafos(doc)):
        titulo = p.style.name.startswith("Heading") or p.text.strip() in subtitulos or i == 0
        if not p.style.name.startswith("Heading"):
            p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        for r in p.runs:
            r.font.name = FUENTE
            fijar_fuente(r._element)
            if titulo:
                r.font.bold = True
                r.font.italic = False
                r.font.size = Pt(11)
                r.font.color.rgb = RGBColor(0, 0, 0)
    for seccion in doc.sections:
        enc = seccion.header
        enc.is_linked_to_previous = False
        p = enc.paragraphs[0] if enc.paragraphs else enc.add_paragraph()
        p.text = ""
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.add_run().add_picture(str(LOGO), width=Cm(5.5))
        pie = seccion.footer
        pie.is_linked_to_previous = False
        for i, linea in enumerate(PIE):
            q = pie.paragraphs[0] if i == 0 and pie.paragraphs else pie.add_paragraph()
            q.text = ""
            q.alignment = WD_ALIGN_PARAGRAPH.CENTER
            q.paragraph_format.space_before = Pt(0)
            q.paragraph_format.space_after = Pt(0)
            if i == 0:
                borde_superior(q)
            r = q.add_run(linea)
            r.font.name = FUENTE
            fijar_fuente(r._element)
            r.font.size = Pt(8)
            r.font.color.rgb = RGBColor(0x1F, 0x2A, 0x44)
    doc.save(ruta)


def borde_superior(p):
    ppr = p._p.get_or_add_pPr()
    bdr = ppr.makeelement(qn("w:pBdr"), {})
    top = bdr.makeelement(qn("w:top"), {qn("w:val"): "single", qn("w:sz"): "6",
                                        qn("w:space"): "4", qn("w:color"): "1F4E9C"})
    bdr.append(top)
    ppr.append(bdr)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("entrada")
    ap.add_argument("salida")
    ap.add_argument("--subtitulos", nargs="*", default=[], help="textos adicionales a poner en negrita")
    a = ap.parse_args()
    subprocess.run(["pandoc", a.entrada, "-f", "markdown", "-t", "docx", "-o", a.salida], check=True)
    formatear(a.salida, SUBTITULOS | set(a.subtitulos))


if __name__ == "__main__":
    main()
