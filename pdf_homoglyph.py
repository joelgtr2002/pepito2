import fitz
doc = fitz.open()
page = doc.new_page()
texto = (
    "Lorem ipsum dolor sit amet, consectetur adipiscing elit. "
    "Sed do eiusmod tempor incididunt ut labore et dolore magna aliqua. "
    "Ut enim ad minim veniam, quis nostrud exercitation ullamco laboris nisi "
    "ut aliquip ex ea commodo consequat. Duis aute irure dolor in reprehenderit "
    "in voluptate velit esse cillum dolore eu fugiat nulla pariatur. "
    "Excepteur sint occaecat cupidatat non proident, sunt in culpa qui officia "
    "deserunt mollit anim id est laborum. "
    "This is a cover text with many letters: a, b, c, d, e, f, g, h, i, j, k, l, m, "
    "n, o, p, q, r, s, t, u, v, w, x, y, z. Repeat: abcdefghijklmnopqrstuvwxyz. "
    "The quick brown fox jumps over the lazy dog. "
    "Pack my box with five dozen liquor jugs. "
    "How vexingly quick daft zebras jump!"
)
rect = fitz.Rect(50, 50, page.rect.width - 50, page.rect.height - 50)
page.insert_textbox(rect, texto, fontsize=12, fontname="Helvetica", align=0)
doc.save("test_original.pdf")
doc.close()
print("test_original.pdf creado con", len(texto), "caracteres.")