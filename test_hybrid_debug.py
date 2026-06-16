from pdf_utils import extract_text_from_pdf, save_text_to_pdf
from stego_core import embed_message, extract_message, get_homoglyph_capacity, extract_homoglyph, FROM_HG, ALPHABETS

original = extract_text_from_pdf("test_hybrid.pdf").replace('\n', ' ')
mensaje = "HybridOK"  # mensaje corto para diagnóstico

# Incrustar y guardar
stego = embed_message(original, mensaje, "hybrid")
save_text_to_pdf(stego, "test_hybrid_debug.pdf", font_path="DejaVuSans.ttf")
recovered = extract_text_from_pdf("test_hybrid_debug.pdf").replace('\n', ' ')

# Comparar carácter por carácter (primeros 300)
print("Diferencias carácter por carácter (primeros 300):")
for i, (c1, c2) in enumerate(zip(stego[:300], recovered[:300])):
    if c1 != c2:
        print(f"Pos {i}: stego=U+{ord(c1):04X} ({c1!r})  recovered=U+{ord(c2):04X} ({c2!r})")

# Capacidad homoglifos en recuperado
cap_rec = get_homoglyph_capacity(recovered)
print(f"\nCapacidad homoglifos en recuperado: {cap_rec} bits (necesarios 64+{len(mensaje)*8}={64+len(mensaje)*8})")

# Extraer los primeros 64 bits manualmente
header = extract_homoglyph(recovered, 64)
print(f"Header extraído ({len(header)} bits): {header[:64]}")
if len(header) >= 64:
    msg_len = int(header[:32], 2)
    crc = header[32:64]
    print(f"  -> msg_len={msg_len}, crc={crc}")
else:
    print("  -> No se pudo extraer el header completo")

# Revisar si algún carácter del recovered está fuera de FROM_HG
print("\nCaracteres en recovered que no están en FROM_HG ni ALPHABETS (muestra máx 20):")
faltantes = set()
for c in recovered:
    if not (c in FROM_HG or c.lower() in ALPHABETS):
        faltantes.add(c)
for c in list(faltantes)[:20]:
    print(f"  U+{ord(c):04X} ({c!r})")