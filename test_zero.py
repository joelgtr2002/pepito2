from pdf_utils import extract_text_from_pdf, save_text_to_pdf
from stego_core import embed_message, extract_message

# 1. Extraer texto portador y normalizar saltos (conservamos todo lo demás)
original = extract_text_from_pdf("test_zerow.pdf").replace('\n', ' ')
print(f"1. Texto extraído del PDF original (longitud: {len(original)}):")
print(original[:80], "...\n")

# 2. Mensaje corto (para no agotar la capacidad)
mensaje = "ZeroWidthOK"
print(f"2. Mensaje a incrustar: '{mensaje}' ({len(mensaje)} caracteres, {len(mensaje)*8} bits)")

# 3. Incrustar con zero‑width
try:
    stego = embed_message(original, mensaje, "zero-width")
    print("   Incrustación exitosa.\n")
except Exception as e:
    print("Error al incrustar:", e)
    exit()

# 4. Guardar el PDF esteganográfico
save_text_to_pdf(stego, "test_stego_zerow.pdf", font_path="DejaVuSans.ttf")
print("3. PDF esteganográfico guardado.\n")

# 5. Recuperar texto del PDF generado
recovered = extract_text_from_pdf("test_stego_zerow.pdf").replace('\n', ' ')
print(f"4. Texto recuperado del PDF (longitud: {len(recovered)}):")
print(recovered[:80], "...\n")

# 6. Comparar longitudes (deben ser iguales porque los caracteres invisibles se añaden)
if len(stego) != len(recovered):
    print(f"⚠️ Las longitudes difieren: stego={len(stego)}, recovered={len(recovered)}")
    # Buscar primeras diferencias
    for i, (c1, c2) in enumerate(zip(stego, recovered)):
        if c1 != c2:
            print(f"   Pos {i}: {c1!r} (U+{ord(c1):04X}) != {c2!r} (U+{ord(c2):04X})")
            if i > 30: break
else:
    print("✅ Las longitudes coinciden.\n")

# 7. Extraer el mensaje
try:
    extracted = extract_message(recovered, "zero-width")
    print(f"5. Mensaje extraído: '{extracted}'")
    if extracted == mensaje:
        print("🎉 ¡Round‑trip exitoso! El método zero‑width funciona correctamente.")
    else:
        print("❌ El mensaje extraído no coincide.")
except Exception as e:
    print("❌ Error al extraer:", e)