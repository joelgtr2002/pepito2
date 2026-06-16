from pdf_utils import extract_text_from_pdf, save_text_to_pdf
from stego_core import get_homoglyph_capacity, get_space_capacity, embed_message, extract_message

# 1. Extraer texto del PDF original y normalizar saltos
original = extract_text_from_pdf("test_hybrid.pdf").replace('\n', ' ')
cap_hg = get_homoglyph_capacity(original)
cap_sp = get_space_capacity(original)
total_cap = cap_hg + cap_sp
print(f"1. Capacidad: homoglifos = {cap_hg} bits, espacios = {cap_sp} bits, total = {total_cap} bits")

# 2. Elegir un mensaje que quepa holgadamente pero que use ambas partes
#    Asegurar que cap_hg >= 32 (requisito del híbrido). Si no, avisar.
if cap_hg < 32:
    print("❌ No hay suficientes homoglifos para el híbrido (se necesitan ≥ 32).")
    exit()

# Podemos usar un mensaje que ocupe más bits que los homoglifos solos, para forzar el uso de espacios.
# Por ejemplo, si cap_hg=80, usaremos 120 bits (para que use 80 de homoglifos y 40 de espacios).
available = total_cap - 64  # bits disponibles para el mensaje tras cabecera+CRC
if available < 0:
    print("❌ Capacidad insuficiente incluso para el mensaje más pequeño.")
    exit()
# Tomamos un mensaje que use aprox el 80% de la capacidad total, para ser realista.
msg_len = max(1, int(available * 0.8 // 8))
mensaje = "Hybrid" * (msg_len // 6) + "Hybrid"[:msg_len % 6]  # generar un mensaje de longitud msg_len
print(f"2. Mensaje: '{mensaje}' ({len(mensaje)} caracteres, {len(mensaje)*8} bits)")

# 3. Incrustar
try:
    stego = embed_message(original, mensaje, "hybrid")
    print("   Incrustación exitosa.")
except Exception as e:
    print("Error al incrustar:", e)
    exit()

# 4. Guardar PDF
save_text_to_pdf(stego, "test_stego_hybrid.pdf", font_path="DejaVuSans.ttf")
print("3. PDF guardado.")

# 5. Recuperar texto
recovered = extract_text_from_pdf("test_stego_hybrid.pdf").replace('\n', ' ')
print(f"4. Texto recuperado (longitud: {len(recovered)})")

# 6. Verificar longitudes
if len(stego) != len(recovered):
    print(f"⚠️ Longitudes diferentes: stego={len(stego)}, recovered={len(recovered)}")
else:
    print("✅ Longitudes iguales.")

# 7. Extraer mensaje
try:
    extracted = extract_message(recovered, "hybrid")
    if extracted == mensaje:
        print(f"5. Mensaje extraído: '{extracted}'")
        print("🎉 ¡Round‑trip exitoso! El método híbrido funciona correctamente.")
    else:
        print(f"❌ Mensaje extraído incorrecto: '{extracted}'")
except Exception as e:
    print("❌ Error al extraer:", e)