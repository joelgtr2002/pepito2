import fitz

doc = fitz.open()
page = doc.new_page()
# Texto largo con muchas letras latinas (a,o,p,c,e, etc.) y bastantes espacios
texto = (
    "Lorem ipsum dolor sit amet, consectetur adipiscing elit. "
    "Sed do eiusmod tempor incididunt ut labore et dolore magna aliqua. "
    "Ut enim ad minim veniam, quis nostrud exercitation ullamco laboris nisi "
    "ut aliquip ex ea commodo consequat. Duis aute irure dolor in reprehenderit "
    "in voluptate velit esse cillum dolore eu fugiat nulla pariatur. "
    "Excepteur sint occaecat cupidatat non proident, sunt in culpa qui officia "
    "deserunt mollit anim id est laborum. "
    "The quick brown fox jumps over the lazy dog. "
    "Pack my box with five dozen liquor jugs. "
    "How vexingly quick daft zebras jump! "
    "Another sentence to increase capacity for both homoglyphs and spaces. "
    "We need many letters a, b, c, d, e, f, g, h, i, j, k, l, m, n, o, p, q, r, s, t, u, v, w, x, y, z. "
    "And also many spaces between words so the hybrid method can use both channels. "
    "This is a cover text designed for steganography testing, ensuring at least 32 homoglyph carriers "
    "and enough space capacity to hold a short secret message. "
    "The quick brown fox jumps over the lazy dog repeatedly: abcdefghijklmnopqrstuvwxyz abcdefghijklmnopqrstuvwxyz."
)
rect = fitz.Rect(50, 50, page.rect.width - 50, page.rect.height - 50)
page.insert_textbox(rect, texto, fontsize=12, fontname="Helvetica", align=0)
doc.save("test_hybrid.pdf")
doc.close()
print("test_hybrid.pdf creado.")