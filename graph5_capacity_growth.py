import matplotlib.pyplot as plt
import stego_core as sc

# ---------------------------------------------------------
# 0. Crear automáticamente los textos base EN / ES / RU
# ---------------------------------------------------------
def create_base_texts():
    english_text = (
        "This is an English base text created for capacity measurement experiments. "
        "It contains simple sentences, neutral vocabulary, and a consistent structure "
        "to ensure stable behavior across homoglyph, spaces, zero‑width, and hybrid "
        "steganographic methods. The text is intentionally generic and does not carry "
        "semantic meaning beyond serving as a carrier for experimental evaluation. "
    )

    spanish_text = (
        "Este es un texto base en español creado para los experimentos de medición de capacidad. "
        "Incluye oraciones simples, vocabulario neutro y una estructura uniforme que permite "
        "evaluar de manera estable los métodos de esteganografía homoglyph, spaces, zero‑width "
        "y hybrid. El contenido es genérico y no tiene otro propósito que servir como portador "
        "para las pruebas experimentales del software. "
    )

    russian_text = (
        "Это базовый русский текст, созданный для экспериментов по измерению вместимости. "
        "Он содержит простые предложения, нейтральную лексику и ровную структуру, что обеспечивает "
        "стабильное поведение методов стеганографии homoglyph, spaces, zero‑width и hybrid. "
        "Текст является универсальным и служит исключительно носителем для экспериментальной оценки. "
    )

    with open("english_base.txt", "w", encoding="utf-8") as f:
        f.write(english_text)

    with open("spanish_base.txt", "w", encoding="utf-8") as f:
        f.write(spanish_text)

    with open("russian_base.txt", "w", encoding="utf-8") as f:
        f.write(russian_text)

    print("Base texts created: english_base.txt, spanish_base.txt, russian_base.txt")


# ---------------------------------------------------------
# 1. Generar texto de longitud específica
# ---------------------------------------------------------
def generate_text(base_text: str, length: int) -> str:
    if len(base_text) >= length:
        return base_text[:length]
    reps = (length // len(base_text)) + 1
    return (base_text * reps)[:length]


# ---------------------------------------------------------
# 2. Medir capacidad para los 4 métodos
# ---------------------------------------------------------
def measure_capacity(text: str) -> dict:
    return {
        "homoglyph": sc.get_homoglyph_capacity(text),
        "spaces": sc.get_space_capacity(text),
        "zero_width": sc.get_zw_capacity(text),
        "hybrid": sc.get_homoglyph_capacity(text) + sc.get_space_capacity(text),
    }


# ---------------------------------------------------------
# 3. Longitudes requeridas por la tesis
# ---------------------------------------------------------
LENGTHS = [500, 1000, 1500, 2000]


# ---------------------------------------------------------
# 4. Textos base por idioma
# ---------------------------------------------------------
LANGS = {
    "English": "english_base.txt",
    "Spanish": "spanish_base.txt",
    "Russian": "russian_base.txt",
}


# ---------------------------------------------------------
# 5. Bucle principal de experimento
# ---------------------------------------------------------
def main():
    create_base_texts()

    results = {}

    for lang, filename in LANGS.items():
        with open(filename, "r", encoding="utf-8") as f:
            base_text = f.read()

        results[lang] = {
            "homoglyph": [],
            "spaces": [],
            "zero_width": [],
            "hybrid": [],
        }

        for L in LENGTHS:
            text = generate_text(base_text, L)
            caps = measure_capacity(text)

            results[lang]["homoglyph"].append(caps["homoglyph"])
            results[lang]["spaces"].append(caps["spaces"])
            results[lang]["zero_width"].append(caps["zero_width"])
            results[lang]["hybrid"].append(caps["hybrid"])

    # -----------------------------------------------------
    # 6. Un gráfico por idioma (como pide tu profe)
    # -----------------------------------------------------
    for lang in LANGS.keys():
        plt.figure(figsize=(10, 6))
        plt.plot(LENGTHS, results[lang]["homoglyph"], marker="o", label="Homoglyph")
        plt.plot(LENGTHS, results[lang]["spaces"], marker="o", label="Spaces")
        plt.plot(LENGTHS, results[lang]["zero_width"], marker="o", label="Zero‑Width")
        plt.plot(LENGTHS, results[lang]["hybrid"], marker="o", label="Hybrid")

        plt.title(f"Capacity growth as a function of text length ({lang})")
        plt.xlabel("Text length (characters)")
        plt.ylabel("Capacity (bits)")
        plt.grid(True)
        plt.legend()
        plt.tight_layout()
        plt.savefig(f"graph5_{lang.lower()}_capacity_growth.png", dpi=300)
        plt.close()

    print("Graph 5 generated successfully for English, Spanish, and Russian.")


if __name__ == "__main__":
    main()
