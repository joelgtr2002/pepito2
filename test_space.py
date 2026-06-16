from pdf_utils import extract_text_from_pdf, save_text_to_pdf
from stego_core import get_space_capacity, embed_message, extract_message

original = extract_text_from_pdf("test_space.pdf").replace('\n', ' ')
print(f"1. Texto extraído (longitud: {len(original)}):", original[:80], "...\n")

# Calcular capacidad
cap = get_space_capacity(original)
print(f"   Capacidad de espacios: {cap} bits")

# Mensaje mínimo para que quepa
mensaje = "OK"   # 2 caracteres → 16 bits, total cabecera 64+16 = 80 bits
if cap < 64 + len(mensaje)*8:
    print("   ¡Capacidad insuficiente incluso para este mensaje! Aumenta el texto en el PDF.")
    exit()

print(f"2. Mensaje a incrustar: '{mensaje}' ({len(mensaje)} caracteres, {len(mensaje)*8} bits)")
try:
    stego = embed_message(original, mensaje, "spaces")
    print("   Incrustación exitosa.\n")
except Exception as e:
    print("Error al incrustar:", e)
    exit()

save_text_to_pdf(stego, "test_stego_space.pdf", font_path="DejaVuSans.ttf")
print("3. PDF esteganográfico guardado.\n")

recovered = extract_text_from_pdf("test_stego_space.pdf").replace('\n', ' ')
print(f"4. Texto recuperado (longitud: {len(recovered)}):", recovered[:80], "...\n")

print(f"   Longitudes: stego={len(stego)}, recovered={len(recovered)}")
if len(stego) != len(recovered):
    print("⚠️ Las longitudes NO coinciden (los espacios dobles se colapsaron).")
else:
    print("✅ Las longitudes coinciden (inesperado).")

try:
    extracted = extract_message(recovered, "spaces")
    print(f"5. Mensaje extraído: '{extracted}'")
    if extracted == mensaje:
        print("🎉 ¡Round-trip exitoso (muy improbable)!")
    else:
        print("❌ El mensaje extraído no coincide.")
except Exception as e:
    print("❌ Error al extraer (esperado):", e)
    print("   -> El método de espacios NO es fiable con esta librería PDF.")