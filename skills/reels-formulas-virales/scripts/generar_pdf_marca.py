#!/usr/bin/env python3
"""
Generador de PDFs de marca (lead magnets) — plantilla genérica.
Estética por defecto de Santorini: fondo ciruela #1c0b16, acento rosa #fe82c5, Bebas Neue + DM Sans (ambas OFL, ver ../assets/OFL.txt).
Requiere la librería reportlab (pip install reportlab; no se instala desde el repo).
Todo lo de marca (handle, nombre, autor, frase de cierre, paleta) se pasa por parámetros.

Uso como módulo:
    from generar_pdf_marca import GeneradorPDFMarca
    g = GeneradorPDFMarca("salida.pdf", titulo="MI GUÍA", handle="@tu_handle",
                          marca="TU MARCA", autor="Tu Nombre — Tu Marca",
                          frase_cierre="Tu frase de marca.",
                          colores={"acento": "#fe82c5"})  # opcional: fondo, card, acento, acento_suave, texto, gris
    g.portada(kicker="GUÍA GRATUITA", titulo_grande="INVESTIGA A TU\nCOMPETENCIA CON IA", sub="...")
    g.seccion("PASO 1", "Título del paso")
    g.parrafo("Texto...")
    g.vineta("Item...")
    g.caja_dorada("PRO TIP", "Texto destacado...")
    g.bloque_prompt("texto de prompt copiable")
    g.cierre(cta_titulo="...", cta_texto="...", url="...")
    g.guardar()

Fuentes: busca BebasNeue-Regular.ttf, DMSans-400.ttf, DMSans-700.ttf en ./fonts, en ../assets
(junto a la skill) o en la carpeta indicada por la variable de entorno PDF_MARCA_FONTS.
Si no existen, usa Helvetica (no descarga nada).
"""
import os, tempfile
from reportlab.lib.pagesizes import letter
from reportlab.lib.units import mm
from reportlab.lib.colors import HexColor
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.utils import simpleSplit

# Paleta por defecto (Santorini: studio/src/marca/marca.json). Se sobreescribe por instancia con el parámetro `colores`.
PALETA_DEFAULT = {
    "fondo": "#1c0b16",
    "card": "#2a1422",
    "acento": "#fe82c5",
    "acento_suave": "#e0338a",
    "texto": "#fff5fa",
    "gris": "#c9a9bb",
    "prompt_fondo": "#2a1422",
    "prompt_texto": "#c9a9bb",
}

FUENTES = {
    "Bebas": "BebasNeue-Regular.ttf",
    "DMSans": "DMSans-400.ttf",
    "DMSans-Bold": "DMSans-700.ttf",
}

CACHE_FUENTES = os.environ.get("PDF_MARCA_FONTS") or os.path.join(tempfile.gettempdir(), "pdf_marca_fonts")

def _registrar_fuentes():
    for carpeta in ("fonts", CACHE_FUENTES, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets")):
        if all(os.path.exists(os.path.join(carpeta, f)) for f in FUENTES.values()):
            for nombre, archivo in FUENTES.items():
                pdfmetrics.registerFont(TTFont(nombre, os.path.join(carpeta, archivo)))
            return True
    return False

class GeneradorPDFMarca:
    def __init__(self, ruta, titulo="", subtitulo="", handle="@tu_handle",
                 marca="TU MARCA", autor="", frase_cierre="", colores=None):
        self.tiene_fuentes = _registrar_fuentes()
        pal = dict(PALETA_DEFAULT, **(colores or {}))
        self.NEGRO = HexColor(pal["fondo"])
        self.NEGRO_CARD = HexColor(pal["card"])
        self.DORADO = HexColor(pal["acento"])
        self.DORADO_SUAVE = HexColor(pal["acento_suave"])
        self.BLANCO = HexColor(pal["texto"])
        self.GRIS = HexColor(pal["gris"])
        self.PROMPT_FONDO = HexColor(pal["prompt_fondo"])
        self.PROMPT_TEXTO = HexColor(pal["prompt_texto"])
        self.marca = marca
        self.autor = autor or marca
        self.frase_cierre = frase_cierre
        self.f_titulo = "Bebas" if self.tiene_fuentes else "Helvetica-Bold"
        self.f_texto = "DMSans" if self.tiene_fuentes else "Helvetica"
        self.f_bold = "DMSans-Bold" if self.tiene_fuentes else "Helvetica-Bold"
        self.c = canvas.Canvas(ruta, pagesize=letter)
        self.W, self.H = letter
        self.mx = 22 * mm
        self.handle = handle
        self.titulo_doc = titulo
        self.y = None
        self.num_pagina = 0

    # ---------- infraestructura de página ----------
    def _fondo(self):
        self.c.setFillColor(self.NEGRO)
        self.c.rect(0, 0, self.W, self.H, stroke=0, fill=1)

    def _pie(self):
        self.c.setFont(self.f_texto, 8)
        self.c.setFillColor(self.GRIS)
        self.c.drawString(self.mx, 12 * mm, self.handle)
        self.c.drawRightString(self.W - self.mx, 12 * mm, f"{self.num_pagina:02d}")
        self.c.setStrokeColor(self.DORADO_SUAVE)
        self.c.setLineWidth(0.4)
        self.c.line(self.mx, 16 * mm, self.W - self.mx, 16 * mm)

    def _nueva_pagina(self):
        if self.num_pagina > 0:
            self.c.showPage()
        self.num_pagina += 1
        self._fondo()
        if self.num_pagina > 1:
            self._pie()
        self.y = self.H - 28 * mm

    def _asegurar_espacio(self, alto):
        if self.y is None or self.y - alto < 22 * mm:
            self._nueva_pagina()

    def _texto_envuelto(self, texto, fuente, tam, color, interlineado=1.45, sangria=0):
        ancho = self.W - 2 * self.mx - sangria
        lineas = simpleSplit(texto, fuente, tam, ancho)
        alto = len(lineas) * tam * interlineado
        self._asegurar_espacio(alto + 4)
        self.c.setFont(fuente, tam)
        self.c.setFillColor(color)
        for ln in lineas:
            self.c.drawString(self.mx + sangria, self.y, ln)
            self.y -= tam * interlineado
        return alto

    # ---------- bloques públicos ----------
    def portada(self, kicker, titulo_grande, sub, pie_extra=""):
        self._nueva_pagina()
        cx = self.W / 2
        self.c.setStrokeColor(self.DORADO); self.c.setLineWidth(1)
        self.c.line(cx - 14 * mm, self.H - 55 * mm, cx + 14 * mm, self.H - 55 * mm)
        self.c.setFont(self.f_texto, 11); self.c.setFillColor(self.DORADO)
        self.c.drawCentredString(cx, self.H - 68 * mm, kicker.upper())
        y = self.H - 100 * mm
        for linea in titulo_grande.split("\n"):
            self.c.setFont(self.f_titulo, 42); self.c.setFillColor(self.BLANCO)
            self.c.drawCentredString(cx, y, linea)
            y -= 16 * mm
        self.c.setFillColor(self.GRIS)
        for i, ln in enumerate(simpleSplit(sub, self.f_texto, 12, self.W - 70 * mm)):
            self.c.setFont(self.f_texto, 12)
            self.c.drawCentredString(cx, y - 6 * mm - i * 6.5 * mm, ln)
        self.c.setFont(self.f_titulo, 15); self.c.setFillColor(self.DORADO)
        self.c.drawCentredString(cx, 40 * mm, self.marca.upper())
        self.c.setFont(self.f_texto, 10); self.c.setFillColor(self.GRIS)
        self.c.drawCentredString(cx, 33 * mm, self.handle + ("   ·   " + pie_extra if pie_extra else ""))
        self.y = 20 * mm  # fuerza nueva página en el siguiente bloque

    def seccion(self, kicker, titulo):
        self._asegurar_espacio(30 * mm)
        self.y -= 6 * mm
        self.c.setFont(self.f_texto, 10); self.c.setFillColor(self.DORADO)
        self.c.drawString(self.mx, self.y, kicker.upper())
        self.y -= 10 * mm
        self.c.setFont(self.f_titulo, 24); self.c.setFillColor(self.BLANCO)
        self.c.drawString(self.mx, self.y, titulo.upper())
        self.y -= 5 * mm
        self.c.setStrokeColor(self.DORADO_SUAVE); self.c.setLineWidth(0.6)
        self.c.line(self.mx, self.y, self.mx + 30 * mm, self.y)
        self.y -= 8 * mm

    def parrafo(self, texto, color=None):
        self._texto_envuelto(texto, self.f_texto, 10.5, color or self.BLANCO)
        self.y -= 3 * mm

    def vineta(self, texto, marcador="—"):
        ancho = self.W - 2 * self.mx - 8 * mm
        lineas = simpleSplit(texto, self.f_texto, 10.5, ancho)
        self._asegurar_espacio(len(lineas) * 15 + 4)
        self.c.setFont(self.f_bold, 10.5); self.c.setFillColor(self.DORADO)
        self.c.drawString(self.mx, self.y, marcador)
        self.c.setFont(self.f_texto, 10.5); self.c.setFillColor(self.BLANCO)
        for ln in lineas:
            self.c.drawString(self.mx + 8 * mm, self.y, ln)
            self.y -= 10.5 * 1.45
        self.y -= 1.5 * mm

    def caja_dorada(self, etiqueta, texto):
        ancho = self.W - 2 * self.mx
        lineas = simpleSplit(texto, self.f_texto, 10, ancho - 12 * mm)
        alto = len(lineas) * 14.5 + 16 * mm
        self._asegurar_espacio(alto + 6 * mm)
        self.y -= 2 * mm
        top = self.y
        self.c.setFillColor(self.NEGRO_CARD)
        self.c.roundRect(self.mx, top - alto, ancho, alto, 3 * mm, stroke=0, fill=1)
        self.c.setStrokeColor(self.DORADO); self.c.setLineWidth(1.2)
        self.c.line(self.mx, top - alto, self.mx, top)
        self.c.setFont(self.f_bold, 9); self.c.setFillColor(self.DORADO)
        self.c.drawString(self.mx + 6 * mm, top - 8 * mm, etiqueta.upper())
        yy = top - 15 * mm
        self.c.setFont(self.f_texto, 10); self.c.setFillColor(self.BLANCO)
        for ln in lineas:
            self.c.drawString(self.mx + 6 * mm, yy, ln)
            yy -= 14.5
        self.y = top - alto - 6 * mm

    def bloque_prompt(self, texto, etiqueta="PROMPT — CÓPIALO TAL CUAL"):
        ancho = self.W - 2 * self.mx
        lineas = []
        for parr in texto.split("\n"):
            lineas += simpleSplit(parr, "Courier", 8.8, ancho - 12 * mm) or [""]
        alto = len(lineas) * 12.5 + 16 * mm
        self._asegurar_espacio(alto + 6 * mm)
        top = self.y
        self.c.setFillColor(self.PROMPT_FONDO)
        self.c.roundRect(self.mx, top - alto, ancho, alto, 2 * mm, stroke=1, fill=1)
        self.c.setStrokeColor(self.DORADO_SUAVE)
        self.c.setFont(self.f_bold, 8); self.c.setFillColor(self.DORADO)
        self.c.drawString(self.mx + 6 * mm, top - 7 * mm, etiqueta)
        yy = top - 14 * mm
        self.c.setFont("Courier", 8.8); self.c.setFillColor(self.PROMPT_TEXTO)
        for ln in lineas:
            self.c.drawString(self.mx + 6 * mm, yy, ln)
            yy -= 12.5
        self.y = top - alto - 6 * mm

    def cierre(self, cta_titulo, cta_texto, url=""):
        self._nueva_pagina()
        cx = self.W / 2
        self.c.setFont(self.f_titulo, 30); self.c.setFillColor(self.BLANCO)
        self.c.drawCentredString(cx, self.H - 90 * mm, cta_titulo.upper())
        self.c.setFillColor(self.GRIS)
        for i, ln in enumerate(simpleSplit(cta_texto, self.f_texto, 11.5, self.W - 70 * mm)):
            self.c.setFont(self.f_texto, 11.5)
            self.c.drawCentredString(cx, self.H - 104 * mm - i * 7 * mm, ln)
        if url:
            self.c.setFont(self.f_bold, 13); self.c.setFillColor(self.DORADO)
            self.c.drawCentredString(cx, self.H - 140 * mm, url)
        self.c.setStrokeColor(self.DORADO); self.c.setLineWidth(1)
        self.c.line(cx - 14 * mm, 50 * mm, cx + 14 * mm, 50 * mm)
        if self.frase_cierre:
            self.c.setFont(self.f_texto, 9.5); self.c.setFillColor(self.GRIS)
            self.c.drawCentredString(cx, 42 * mm, self.frase_cierre)

    def guardar(self):
        self.c.setTitle(self.titulo_doc)
        self.c.setAuthor(self.autor)
        self.c.save()

if __name__ == "__main__":
    salida = os.path.join(tempfile.gettempdir(), "test_marca.pdf")
    g = GeneradorPDFMarca(salida, titulo="Test", handle="@tu_handle", marca="Tu Marca",
                          frase_cierre="Tu frase de marca aquí.")
    g.portada("guía gratuita", "TÍTULO DE\nPRUEBA", "Subtítulo de prueba del sistema de marca.")
    g.seccion("Paso 1", "Sección de prueba")
    g.parrafo("Párrafo de prueba con el sistema de diseño dark luxury.")
    g.vineta("Viñeta de prueba uno.")
    g.caja_dorada("Pro tip", "Caja destacada de prueba.")
    g.bloque_prompt("Prompt de prueba para copiar.")
    g.cierre("¿Listo?", "Texto de cierre.", "instagram.com/tu_handle")
    g.guardar()
    print("OK " + salida)
