# language.py
# Mensajes multilenguaje para la aplicación StegoText
# Soporta: español (es), inglés (en), ruso (ru)
# Uso: from language import L; L.msg("info_embedding", bytes, method)

LANG = "es"  # valor por defecto; la GUI debe actualizarlo según el selector

LANGUAGES = {
    "es": {
        "app_title": "StegoText por Joel Chimbo - Esteganografía en PDFs",
        "lbl_file": "Archivo PDF:",
        "btn_open": "Abrir",
        "btn_extract_text": "Extraer texto",
        "lbl_carrier": "Texto portador",
        "lbl_secret": "Mensaje secreto",
        "lbl_method": "Método",
        "btn_embed": "Incrustar mensaje",
        "btn_extract_msg": "Extraer mensaje",
        "btn_save": "Guardar PDF",
        "capacity_label": "Capacidad: homoglyph {} | spaces {} | zero-width {}",
        "log_area_title": "Registro",
        "method_homoglyph": "homoglyph",
        "method_spaces": "spaces",
        "method_zero_width": "zero-width",
        "method_hybrid": "hybrid",
        "warning_no_pdf": "Selecciona un archivo PDF primero.",
        "warning_no_carrier": "No hay texto portador.",
        "warning_no_message": "Escribe el mensaje secreto.",
        "warning_normalize": "El texto portador no está en NFC. ¿Normalizar antes de incrustar?",
        "error_extract": "No se pudo extraer texto",
        "error_embed": "No se pudo incrustar",
        "error_extract_msg": "No se pudo extraer el mensaje",
        "error_save": "No se pudo guardar PDF",
        "info_extracted": "Extracción completada.",
        "info_embedding": "Incrustando mensaje ({} bytes) usando {} ...",
        "info_embedded": "Incrustación completada.",
        "info_extracting": "Extrayendo mensaje usando {} ...",
        "info_saving": "Guardando PDF en {} ...",
        "info_saved": "PDF guardado.",
        "msg_extracted_title": "Mensaje extraído",
        "lang_selector": "Idioma:",
        "requirements_hint": (
            "Requisitos para incrustar y extraer correctamente:\n"
            "1) El texto portador debe estar en NFC.\n"
            "2) Debe haber capacidad suficiente (homoglyphs/espacios/zero-width).\n"
            "3) Para extraer, usa el mismo método que se usó al incrustar.\n"
            "4) No edites el texto entre incrustar y extraer."
        ),
    },
    "en": {
        "app_title": "StegoText by Joel Chimbo - Steganography in PDFs",
        "lbl_file": "PDF file:",
        "btn_open": "Open",
        "btn_extract_text": "Extract text",
        "lbl_carrier": "Carrier text",
        "lbl_secret": "Secret message",
        "lbl_method": "Method",
        "btn_embed": "Embed message",
        "btn_extract_msg": "Extract message",
        "btn_save": "Save PDF",
        "capacity_label": "Capacity: homoglyph {} | spaces {} | zero-width {}",
        "log_area_title": "Log",
        "method_homoglyph": "homoglyph",
        "method_spaces": "spaces",
        "method_zero_width": "zero-width",
        "method_hybrid": "hybrid",
        "warning_no_pdf": "Please select a PDF file first.",
        "warning_no_carrier": "No carrier text.",
        "warning_no_message": "Write the secret message.",
        "warning_normalize": "The carrier text is not in NFC. Normalize before embedding?",
        "error_extract": "Could not extract text",
        "error_embed": "Could not embed",
        "error_extract_msg": "Could not extract message",
        "error_save": "Could not save PDF",
        "info_extracted": "Extraction completed.",
        "info_embedding": "Embedding message ({} bytes) using {} ...",
        "info_embedded": "Embedding completed.",
        "info_extracting": "Extracting message using {} ...",
        "info_saving": "Saving PDF to {} ...",
        "info_saved": "PDF saved.",
        "msg_extracted_title": "Extracted message",
        "lang_selector": "Language:",
        "requirements_hint": (
            "Requirements for successful embedding and extraction:\n"
            "1) Carrier text must be in NFC.\n"
            "2) Capacity must be sufficient (homoglyphs/spaces/zero-width).\n"
            "3) For extraction, use the same method used for embedding.\n"
            "4) Do not edit the text between embedding and extraction."
        ),
    },
    "ru": {
        "app_title": "StegoText от Joel Chimbo - Стеганография в PDF",
        "lbl_file": "PDF файл:",
        "btn_open": "Открыть",
        "btn_extract_text": "Извлечь текст",
        "lbl_carrier": "Текст-контейнер",
        "lbl_secret": "Секретное сообщение",
        "lbl_method": "Метод",
        "btn_embed": "Внедрить сообщение",
        "btn_extract_msg": "Извлечь сообщение",
        "btn_save": "Сохранить PDF",
        "capacity_label": "Ёмкость: homoglyph {} | spaces {} | zero-width {}",
        "log_area_title": "Журнал",
        "method_homoglyph": "homoglyph",
        "method_spaces": "spaces",
        "method_zero_width": "zero-width",
        "method_hybrid": "hybrid",
        "warning_no_pdf": "Сначала выберите PDF файл.",
        "warning_no_carrier": "Нет текста-контейнера.",
        "warning_no_message": "Напишите секретное сообщение.",
        "warning_normalize": "Текст-контейнер не в NFC. Нормализовать перед внедрением?",
        "error_extract": "Не удалось извлечь текст",
        "error_embed": "Не удалось внедрить",
        "error_extract_msg": "Не удалось извлечь сообщение",
        "error_save": "Не удалось сохранить PDF",
        "info_extracted": "Извлечение завершено.",
        "info_embedding": "Внедрение сообщения ({} байт) методом {} ...",
        "info_embedded": "Внедрение завершено.",
        "info_extracting": "Извлечение сообщения методом {} ...",
        "info_saving": "Сохранение PDF в {} ...",
        "info_saved": "PDF сохранён.",
        "msg_extracted_title": "Извлечённое сообщение",
        "lang_selector": "Язык:",
        "requirements_hint": (
            "Требования для корректного внедрения и извлечения:\n"
            "1) Текст-контейнер должен быть в NFC.\n"
            "2) Ёмкость должна быть достаточной (хомоглифы/пробелы/нулевой ширины).\n"
            "3) Для извлечения используйте тот же метод, что и при внедрении.\n"
            "4) Не редактируйте текст между внедрением и извлечением."
        ),
    }
}

def set_lang(code: str):
    """Establece el idioma global. La GUI debe llamar a esto cuando el usuario cambie el selector."""
    global LANG
    if code in LANGUAGES:
        LANG = code
    else:
        raise ValueError(f"Unsupported language code: {code}")

def msg(key: str, *args, **kwargs) -> str:
    """Devuelve el mensaje formateado para el idioma actual."""
    lang = LANG if LANG in LANGUAGES else "es"
    template = LANGUAGES[lang].get(key, "")
    if args or kwargs:
        try:
            return template.format(*args, **kwargs)
        except Exception:
            return template
    return template