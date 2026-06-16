from pdf_utils import extract_text_from_pdf, save_text_to_pdf
from stego_core import embed_message, extract_message, get_homoglyph_capacity

original = extract_text_from_pdf("test_hybrid.pdf").replace('\n', ' ')
mensaje = "Hybrid" * 16  # 80 caracteres, 640 bits + 64 = 704 bits
print(f"Mensaje: {len(mensaje)} caracteres, {len(mensaje)*8} bits")

stego = embed_message(original, mensaje, "hybrid")
save_text_to_pdf(stego, "test_hybrid_largo.pdf", font_path="DejaVuSans.ttf")
recovered = extract_text_from_pdf("test_hybrid_largo.pdf").replace('\n', ' ')

print(f"Longitudes: stego={len(stego)}, recovered={len(recovered)}")

# Buscar todas las diferencias
diferencias = []
for i, (c1, c2) in enumerate(zip(stego, recovered)):
    if c1 != c2:
        diferencias.append((i, c1, c2))
        if len(diferencias) >= 50:
            break

if diferencias:
    print(f"Se encontraron {len(diferencias)} diferencias (mostrando hasta 50):")
    for pos, c1, c2 in diferencias:
        print(f"Pos {pos}: stego=U+{ord(c1):04X} ({c1!r})  recovered=U+{ord(c2):04X} ({c2!r})")
else:
    print("✅ Ninguna diferencia en los primeros caracteres.")

# Intentar extraer
try:
    extracted = extract_message(recovered, "hybrid")
    print(f"Extraído: '{extracted}'")
except Exception as e:
    print("Error:", e)
    # Verificar capacidad real de homoglifos en el texto recuperado
cap_rec = get_homoglyph_capacity(recovered)
print(f"Capacidad homoglifos en recovered: {cap_rec} (necesaria: {64+len(mensaje)*8})")

# Contar cuántos bits se pueden extraer realmente
from stego_core import extract_homoglyph
bits_extraidos = extract_homoglyph(recovered, cap_rec)
print(f"Bits extraídos de homoglifos: {len(bits_extraidos)}")