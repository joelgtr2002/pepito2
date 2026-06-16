from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import parse_xml

def add_equation_simple(doc, text, alignment=WD_ALIGN_PARAGRAPH.CENTER):
    """Ecuación de una línea (ej: H = {(a, а), …})"""
    p = doc.add_paragraph()
    p.alignment = alignment
    omath = parse_xml(
        f'<m:oMath xmlns:m="http://schemas.openxmlformats.org/officeDocument/2006/math">'
        f'<m:r><m:t xml:space="preserve">{text}</m:t></m:r>'
        f'</m:oMath>'
    )
    p._p.append(omath)
    return p

def add_equation_cases(doc, *rows, alignment=WD_ALIGN_PARAGRAPH.CENTER):
    """
    Función definida por partes con llave izquierda.
    rows: tuplas (expresión, condición) para cada línea.
    Ejemplo:
      add_equation_cases(doc, ("φ(cᵢ)", "if hⱼ = 0"), ("cᵢ", "if hⱼ = 1"))
    """
    p = doc.add_paragraph()
    p.alignment = alignment
    # Se construye la estructura <m:oMath> con <m:d> (delimitador)
    # y un <m:e> por cada línea (expr, cond).
    rows_xml = ""
    for expr, cond in rows:
        rows_xml += (
            f'<m:e>'
            f'<m:r><m:t xml:space="preserve">{expr}, {cond}</m:t></m:r>'
            f'</m:e>'
        )
    omath = parse_xml(
        f'<m:oMath xmlns:m="http://schemas.openxmlformats.org/officeDocument/2006/math">'
        f'<m:d>'
        f'<m:dPr>'
        f'<m:begChr m:val="&#x007B;"/>'
        f'<m:endChr m:val=""/>'
        f'<m:grow m:val="1"/>'
        f'</m:dPr>'
        f'{rows_xml}'
        f'</m:d>'
        f'</m:oMath>'
    )
    p._p.append(omath)
    return p

def add_heading_styled(doc, text, level):
    heading = doc.add_heading(text, level=level)
    for run in heading.runs:
        run.font.color.rgb = RGBColor(0, 0, 0)
    return heading

def add_body(doc, text):
    p = doc.add_paragraph()
    run = p.add_run(text)
    run.font.name = 'Times New Roman'
    run.font.size = Pt(12)
    return p

def add_bullet(doc, text):
    p = doc.add_paragraph(style='List Bullet')
    run = p.add_run(text)
    run.font.name = 'Times New Roman'
    run.font.size = Pt(12)
    return p

# =============== Documento ===============
doc = Document()
doc.core_properties.author = "Joel Chimbo"
doc.core_properties.title = "Software for Text Steganography – Models and Analysis"
doc.core_properties.subject = "Text Steganography Thesis"

section = doc.sections[0]
section.top_margin = Cm(2.5)
section.bottom_margin = Cm(2.5)
section.left_margin = Cm(2.5)
section.right_margin = Cm(2.5)

# =========================================
# 1. Math model of homoglyph method
# =========================================
add_heading_styled(doc, "1. Math model of homoglyph method", level=1)
add_body(doc, "Preliminary definitions")
add_body(doc, "Let the cover text be C = (c₁, c₂, …, cₙ), where each cᵢ ∈ Σ (Σ is the set of Unicode characters).")
add_body(doc, "Set of homoglyph pairs:")
add_equation_simple(doc, "H = {(a, а), (o, о), (p, р), (c, с), (e, е)}")
add_body(doc, "The first element is the Latin character, the second the visually identical Cyrillic one.")
add_body(doc, "Let L = { 'a', 'o', 'p', 'c', 'e' } and K = { 'а', 'о', 'р', 'с', 'е' }.")

add_body(doc, "Secret message")
add_body(doc, "M is the string to hide. It is converted to bits via UTF‑8:")
add_equation_simple(doc, "B = bin(M_UTF‑8) = b₁ b₂ … b_L,  b_j ∈ {0,1}")
add_body(doc, "A 32‑bit header with the length L is prepended:")
add_equation_simple(doc, "H = bin(L)₃₂ ‖ B")

add_body(doc, "Embedding")
add_body(doc, "The cover text C is traversed and only those characters belonging to L (the homoglyph carriers) are selected.")
add_body(doc, "For each carrier cᵢ and each bit hⱼ to embed (j = 1,2,…,|H| and j ≤ cap_hg), the stego‑text character sᵢ is defined as:")
# Función por partes con llave
add_equation_cases(doc,
    ("φ(cᵢ)", "if hⱼ = 0"),
    ("cᵢ",   "if hⱼ = 1")
)
add_body(doc, "where φ: L → K is the bijection that maps each Latin letter to its Cyrillic homoglyph (e.g. φ('a') = 'а').")
add_body(doc, "If the character is not a carrier, sᵢ = cᵢ (unchanged).")

add_body(doc, "Extraction")
add_body(doc, "The stego‑text S is examined. For each character sᵢ:")
add_bullet(doc, "If sᵢ ∈ K, record bit 0.")
add_bullet(doc, "If sᵢ ∈ L, record bit 1.")
add_bullet(doc, "Otherwise ignore.")
add_body(doc, "The first 32 bits are read as the header, giving L. Then the next L bits are extracted and converted back to a UTF‑8 string.")

# =========================================
# 2. Math model of the space method
# =========================================
add_heading_styled(doc, "2. Math model of the space method", level=1)
add_body(doc, "Carriers")
add_body(doc, "In the cover text, the spaces between words are the carriers.")
add_body(doc, "Let C be the text after normalising multiple spaces to a single space (except line breaks).")
add_body(doc, "The inter‑word spaces are identified (space tokens from re.split).")
add_body(doc, "Capacity: cap_sp = number of words – 1.")

add_body(doc, "Embedding")
add_body(doc, "For each space sequence eₖ (originally of length 1 after normalisation) and each bit hⱼ of the full sequence H (header + message), assign:")
add_equation_cases(doc,
    ("' '",  "if hⱼ = 0"),
    ("'  '", "if hⱼ = 1")
)
add_body(doc, "The rest of the text (words and punctuation) remains untouched.")

add_body(doc, "Extraction")
add_body(doc, "Inter‑word spaces are located using the regex (?<=\\w)( +)(?=\\w).")
add_body(doc, "For each occurrence:")
add_bullet(doc, "If length = 1 → bit 0.")
add_bullet(doc, "If length = 2 → bit 1.")
add_body(doc, "Again the first 32 bits are the header, then the message bits are extracted.")

# =========================================
# 3. Math model of the hybrid method
# =========================================
add_heading_styled(doc, "3. Math model of the hybrid method (3rd method)", level=1)
add_body(doc, "The hybrid method combines homoglyphs and spaces sequentially.")
add_body(doc, "Let cap_hg be the homoglyph capacity and cap_sp the space capacity.")
add_body(doc, "Initial condition: cap_hg ≥ 32 (at least 32 homoglyph carriers are needed for the header).")

add_body(doc, "Splitting the bit stream")
add_body(doc, "H is the total sequence (header + message) of length 32 + L.")
add_bullet(doc, "First part: H₁ = h₁ … h_cap_hg.")
add_bullet(doc, "Second part (if 32+L > cap_hg): H₂ = h_(cap_hg+1) … h_(32+L).")

add_body(doc, "Embedding")
add_bullet(doc, "1. Embed H₁ into the homoglyph characters using the model from Section 1.")
add_bullet(doc, "2. If H₂ is not empty, normalise the spaces of the temporary stego‑text and embed H₂ into the spaces using the model from Section 2.")

add_body(doc, "Extraction")
add_bullet(doc, "1. Extract all bits from the available homoglyphs (maximum cap_hg).")
add_bullet(doc, "2. Take the first 32 bits as the header → L.")
add_bullet(doc, "3. Total bits to read: 32 + L.")
add_bullet(doc, "   - If 32 + L ≤ cap_hg, all bits come from homoglyphs.")
add_bullet(doc, "   - Otherwise, extract the remaining bits from spaces (32 + L – cap_hg bits).")
add_bullet(doc, "4. Concatenate and convert to text.")

# =========================================
# 4. Examples
# =========================================
add_heading_styled(doc, "4. Examples for each method", level=1)
add_body(doc, "Example cover text (English, to have Latin characters):")
add_body(doc, '"a person can copy a paper or open a document"')
add_body(doc, "(Contains a, o, p, c, e – the homoglyph carriers).")

add_heading_styled(doc, "4.1 Homoglyph", level=2)
add_body(doc, 'Message: "hi".')
add_bullet(doc, 'M = "hi" → UTF‑8 bytes: 0x68 0x69 → bits: 01101000 01101001, length L = 16 bits.')
add_bullet(doc, 'Header (32 bits): 00000000 00000000 00000000 00010000 (16 in binary).')
add_bullet(doc, 'Full sequence H: header + 16 message bits = 48 bits.')
add_body(doc, 'Homoglyph capacity: "a" appears 5 times, "o" 5, "p" 4, "c" 3, "e" 4 → total 21 carriers. Enough for 48 bits.')
add_body(doc, 'Embedding: the first 32 bits are the header. Carriers are replaced: bit 0 → Cyrillic, bit 1 → Latin.')
add_body(doc, 'Example: original "a" (from "a") → bit 0 → becomes \'а\'. "p" in "person" → bit 0 → \'р\', etc.')
add_body(doc, 'Extraction: recover bits by checking whether each carrier is Latin (1) or Cyrillic (0).')

add_heading_styled(doc, "4.2 Spaces", level=2)
add_body(doc, 'Same message "hi". Normalized text has 10 words → 9 inter‑word spaces. Capacity = 9 bits, insufficient.')
add_body(doc, 'Use a longer text (e.g., 50 words → 49 bits).')
add_body(doc, 'Embedding: each space = 1 bit; single space for 0, double space for 1.')
add_body(doc, 'Example fragment: "... copy[  ]a paper ..." (double space) encodes bit 1.')

add_heading_styled(doc, "4.3 Hybrid", level=2)
add_body(doc, 'Text must have at least 32 homoglyphs and some spaces.')
add_body(doc, 'Suppose cap_hg = 50, cap_sp = 20, message of 200 bits.')
add_body(doc, 'Total bits = 232. H₁ = 50 bits (homoglyphs). H₂ = 182 bits needed from spaces, but cap_sp = 20 → error.')
add_body(doc, 'A balance is required; the hybrid method is useful when homoglyph capacity alone is insufficient but the sum of both channels is enough.')

# =========================================
# 5. Evaluate the capacity
# =========================================
add_heading_styled(doc, "5. Evaluate the capacity", level=1)
add_body(doc, "Formal capacity definitions")
add_body(doc, "For a cover text T:")
add_bullet(doc, "Homoglyph capacity C_hg(T) = |{c ∈ T | c ∈ L}|, in bits.")
add_bullet(doc, "Space capacity C_sp(T) = max(0, num_words(T) – 1), after normalising spaces.")
add_bullet(doc, "Hybrid capacity C_hy(T) = C_hg(T) + C_sp(T), with the restriction C_hg ≥ 32.")

add_body(doc, "Embedding rate")
add_body(doc, "Rate = carrier bits / total characters in the text.")
add_body(doc, "In typical English text, the letters {a,o,p,c,e} make up about 30% of characters. Spaces account for about 15‑20% (one space every 5‑6 characters).")
add_body(doc, "The maximum combined rate is about 0.30 + 0.17 = 0.47 bits per character, i.e., ~47 bits per 100 characters.")
add_body(doc, "In a PDF of 5000 characters, around 2350 bits (~293 bytes) can be embedded – acceptable for short messages.")

add_body(doc, "Security and invisibility")
add_bullet(doc, "Homoglyphs: completely invisible to the naked eye; only detectable by analysing Unicode code points.")
add_bullet(doc, "Double spaces: barely noticeable unless the font renders them conspicuously; in a PDF they might be visible when selecting text.")
add_bullet(doc, "The hybrid method increases capacity without adding more suspicion than the individual methods.")

add_body(doc, "Limitations")
add_bullet(doc, "The PDF must preserve exact Unicode characters and spaces during extraction and rewriting. pdfplumber + fpdf2 with DejaVu Sans guarantees this.")
add_bullet(doc, "Space normalisation may alter the visual layout if the original PDF contained intentional multiple spaces.")
add_bullet(doc, "Extraction is fragile if the stego text is modified (e.g., OCR may destroy homoglyphs).")

# =========================================
# 6. Description of the program
# =========================================
add_heading_styled(doc, "6. Description of the program", level=1)
add_body(doc, "Name: StegoPDF")
add_body(doc, "Author: Joel Chimbo")
add_body(doc, "Objective: Hide text messages inside PDF documents by exploiting visually identical Unicode characters (Latin‑Cyrillic homoglyphs) and the number of spaces between words.")

add_body(doc, "Architecture:")
add_bullet(doc, "core.py – functions for text↔bits conversion, embedding and extraction for the three methods (homoglyph, spaces, hybrid).")
add_bullet(doc, "pdf_utils.py – PDF handling using pdfplumber to extract text and fpdf2 to generate a new PDF with the DejaVu Sans font (full Unicode support).")
add_bullet(doc, "gui.py – graphical interface with Tkinter that allows selecting a cover PDF, typing the secret message, choosing the hiding method, estimating capacity, embedding and extracting. Long operations run in separate threads.")
add_bullet(doc, "main.py – entry point that launches the main window.")
add_bullet(doc, "DejaVuSans.ttf – TrueType font containing all required Latin and Cyrillic characters.")

add_body(doc, "Typical workflow (embedding):")
add_bullet(doc, "1. The user selects a cover PDF (only text is extracted; images and formatting are lost in the new PDF).")
add_bullet(doc, "2. The user enters the secret message and chooses the method.")
add_bullet(doc, "3. The capacity is checked; if sufficient, a new PDF with the stego text is generated.")
add_bullet(doc, "4. The resulting PDF is visually identical in terms of text (at the glyph level) but carries the hidden information.")
add_body(doc, "Extraction: The user selects a stego PDF, chooses the same method used for embedding, and the message is recovered.")

# =========================================
# 7. Review of some analogues
# =========================================
add_heading_styled(doc, "7. Review of some analogues", level=1)
add_bullet(doc, "SNOW (Steganographic Nature Of Whitespace): Hides data using spaces and tabs at the end of lines. Similar in spirit to the space method, but uses invisible control characters, not inter‑word space counts.")
add_bullet(doc, "wbStego: Commercial tool that hides data in text, PDF and other formats, supporting multiple methods including space manipulation.")
add_bullet(doc, "Unicode homoglyph attacks: Used in cybersecurity to spoof domain names (e.g., “аррӏе.com” with Cyrillic). In steganography, systems have been proposed that replace ASCII characters with homoglyphs from other alphabets (Cyrillic, Greek, etc.). The homoglyph method in this work is a direct implementation of this technique.")
add_bullet(doc, "Linguistic methods: Synonym substitution, paraphrasing, word reordering – a different branch.")
add_bullet(doc, "Academic tools: stegano, OpenStego, etc. Most focus on images rather than text.")

add_body(doc, "Comparison with this work:")
add_bullet(doc, "It combines two orthogonal channels (homoglyphs and spaces) that do not interfere, enabling a hybrid method that maximises capacity without redundancy.")
add_bullet(doc, "A user‑friendly graphical interface and direct PDF export make it practical for end users.")
add_bullet(doc, "The main limitation is that the output PDF loses the original formatting (only text is preserved), which is acceptable for minimally formatted documents.")

# Guardar
output_path = "Thesis_StegoPDF_Equations_Fixed.docx"
doc.save(output_path)
print(f"Documento generado exitosamente: {output_path}")