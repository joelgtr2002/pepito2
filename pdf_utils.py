# pdf_utils.py
import os
import unicodedata
import fitz

def _normalize_text(s: str) -> str:
    return unicodedata.normalize("NFC", s)

def extract_text_from_pdf(path: str) -> str:
    if not os.path.isfile(path):
        raise FileNotFoundError(f"Archivo no encontrado: {path}")
    doc = fitz.open(path)
    text_parts = []
    for page in doc:
        t = page.get_text("text")
        if t:
            text_parts.append(_normalize_text(t))
    doc.close()
    return "\n".join(text_parts)

def save_text_to_pdf(text: str, output: str, font_path: str = "DejaVuSans.ttf", font_size: int = 8):
    """
    Guarda el texto en un PDF con una página extremadamente ancha
    para que quepa en una sola línea sin cortes ni justificación.
    """
    if not text or not text.strip():
        raise ValueError("El texto está vacío.")
    text = _normalize_text(text)
    if not os.path.isfile(font_path):
        raise FileNotFoundError(f"Font file not found: {font_path}")

    doc = fitz.open()
    # Ancho enorme (10000 puntos ≈ 138.9 pulgadas) y altura pequeña
    page = doc.new_page(width=10000, height=50)
    rect = fitz.Rect(10, 10, page.rect.width - 10, page.rect.height - 10)

    # Insertar fuente con codificación completa
    page.insert_font(fontname="DejaVu", fontfile=font_path, encoding=4, set_simple=False)
    # Escribir el texto (sin alineación que inserte espacios)
    page.insert_textbox(rect, text, fontname="DejaVu", fontsize=font_size,
                        encoding=4, align=0)

    doc.save(output, garbage=4, deflate=True)
    doc.close()