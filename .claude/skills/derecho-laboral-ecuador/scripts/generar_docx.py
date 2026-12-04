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
    "JURIX GLOBAL - Asesoría Legal & Financiera",
    "Ab. Mario Fernando Tufiño Valladares",
    "abg.tufino@outlook.com",
    "fernandotufino@hotmail.com",
    "Telf.: 0987804294 / 0989996634",
    "TikTok: @jurixglobal",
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
            # Con saltos de línea (bloques de firma) se alinea a la izquierda: justificado estira cada línea
            con_saltos = p._p.xpath(".//w:br")
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT if con_saltos else WD_ALIGN_PARAGRAPH.JUSTIFY
        for r in p.runs:
            r.font.name = FUENTE
            fijar_fuente(r._element)
            if titulo:
                r.font.bold = True
                r.font.italic = False
                r.font.size = Pt(11)
                r.font.color.rgb = RGBColor(0, 0, 0)
    mantener_firmas_juntas(doc)
    for seccion in doc.sections:
        enc = seccion.header
        enc.is_linked_to_previous = False
        p = enc.paragraphs[0] if enc.paragraphs else enc.add_paragraph()
        p.text = ""
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.add_run().add_picture(str(LOGO), width=Cm(5.5))
        seccion.bottom_margin = Cm(3.3)
        seccion.footer_distance = Cm(0.8)
        pie = seccion.footer
        pie.is_linked_to_previous = False
        for i, linea in enumerate(PIE):
            q = pie.paragraphs[0] if i == 0 and pie.paragraphs else pie.add_paragraph()
            q.text = ""
            q.alignment = WD_ALIGN_PARAGRAPH.CENTER
            q.paragraph_format.space_before = Pt(0)
            q.paragraph_format.space_after = Pt(0)
            r = q.add_run(linea)
            r.font.name = FUENTE
            fijar_fuente(r._element)
            r.font.size = Pt(8)
            r.font.bold = i == 0
            r.font.color.rgb = RGBColor(0x59, 0x59, 0x59)
    doc.save(ruta)


def mantener_firmas_juntas(doc):
    """Evita que un bloque de firma se parta entre dos páginas.

    Cada bloque con saltos de línea no se divide, y desde "Sírvase proveer" (o, si no
    existe, desde el primer bloque de firma) hasta el final todo queda en la misma página.
    """
    ps = doc.paragraphs
    for p in ps:
        if p._p.xpath(".//w:br"):
            p.paragraph_format.keep_together = True
    inicio = next((i for i, p in enumerate(ps) if p.text.strip().lower().startswith("sírvase proveer")), None)
    if inicio is None:
        inicio = next((i for i, p in enumerate(ps) if p._p.xpath(".//w:br")), None)
    if inicio is None:
        return
    for p in ps[inicio:-1]:
        p.paragraph_format.keep_with_next = True
        p.paragraph_format.keep_together = True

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
