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
    "The quick brown fox jumps over the lazy dog. "
    "Pack my box with five dozen liquor jugs."
)
rect = fitz.Rect(50, 50, page.rect.width - 50, page.rect.height - 50)
page.insert_textbox(rect, texto, fontsize=12, fontname="Helvetica", align=0)
doc.save("test_space.pdf")
doc.close()
print("test_space.pdf creado.")