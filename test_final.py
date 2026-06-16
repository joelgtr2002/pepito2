from pdf_utils import extract_text_from_pdf, save_text_to_pdf
from stego_core import embed_message, extract_message

# 1. Extraer texto y normalizar saltos (conservamos espacios)
original = extract_text_from_pdf("test_original.pdf").replace('\n', ' ')
print(f"1. Texto extraído (longitud: {len(original)}):")
print(original[:80], "...\n")

# 2. Elegir un mensaje corto que seguro quepa
mensaje = "Hola"  # 4 caracteres = 32 bits, total 96 bits
print(f"2. Mensaje a incrustar: '{mensaje}' ({len(mensaje)} caracteres, {len(mensaje)*8} bits)")

# 3. Incrustar
try:
    stego = embed_message(original, mensaje, "homoglyph")
    print("   Incrustación exitosa.\n")
except Exception as e:
    print("Error al incrustar:", e)
    exit()

# 4. Guardar PDF
save_text_to_pdf(stego, "test_stego_def.pdf", font_path="DejaVuSans.ttf")
print("3. PDF guardado.\n")

# 5. Recuperar texto y normalizar igual
recovered = extract_text_from_pdf("test_stego_def.pdf").replace('\n', ' ')
print(f"4. Texto recuperado (longitud: {len(recovered)}):")
print(recovered[:80], "...\n")

# 6. Comparar longitudes
if len(stego) != len(recovered):
    print(f"⚠️ Las longitudes no coinciden: stego={len(stego)}, recovered={len(recovered)}")
    # Buscar primeras diferencias
    for i, (c1, c2) in enumerate(zip(stego, recovered)):
        if c1 != c2:
            print(f"   Pos {i}: {c1!r} (U+{ord(c1):04X}) != {c2!r} (U+{ord(c2):04X})")
            if i > 30: break
else:
    print("✅ Las longitudes coinciden.\n")

# 7. Extraer mensaje
try:
    extracted = extract_message(recovered, "homoglyph")
    print(f"5. Mensaje extraído: '{extracted}'")
    if extracted == mensaje:
        print("🎉 ¡Round-trip exitoso! El sistema funciona correctamente.")
    else:
        print("❌ El mensaje extraído no coincide con el original.")
except Exception as e:
    print("❌ Error al extraer:", e)