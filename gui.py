# gui.py
import tkinter as tk
from tkinter import filedialog, messagebox, scrolledtext, ttk
import os

# Importar módulos del proyecto
from stego_core import (
    get_homoglyph_capacity,
    get_space_capacity,
    get_zw_capacity,
    embed_message,
    extract_message,
)
from pdf_utils import extract_text_from_pdf, save_text_to_pdf
import language as L

# Config
FONT_PATH_DEFAULT = "DejaVuSans.ttf"
DEBUG = False

class StegoGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("")  # se establecerá en _apply_language
        self.pdf_path = None
        self.carrier_text = ""
        self.method = tk.StringVar(value="homoglyph")
        self.lang = tk.StringVar(value="es")
        self.font_path = FONT_PATH_DEFAULT

        self._build_ui()
        self._apply_language()   # aplicar textos en idioma inicial
        self._bind_events()

    def _build_ui(self):
        # --- Marco superior ---
        frm_top = ttk.Frame(self.root, padding=8)
        frm_top.grid(row=0, column=0, sticky="ew")
        frm_top.columnconfigure(2, weight=1)

        self.lbl_file = ttk.Label(frm_top, text="")   # texto dinámico
        self.lbl_file.grid(row=0, column=0, sticky="w")
        self.entry_file = ttk.Entry(frm_top, width=60)
        self.entry_file.grid(row=0, column=1, sticky="ew", padx=6)
        self.btn_open = ttk.Button(frm_top, text="", command=self.open_pdf)
        self.btn_open.grid(row=0, column=2, sticky="e")

        # --- Área de texto portador ---
        self.lbl_carrier = ttk.Label(self.root, text="")
        self.lbl_carrier.grid(row=1, column=0, sticky="w", padx=8)
        self.txt_carrier = scrolledtext.ScrolledText(self.root, wrap="word", height=12)
        self.txt_carrier.grid(row=2, column=0, sticky="nsew", padx=8)
        self.root.rowconfigure(2, weight=1)

        # --- Mensaje secreto y método ---
        frm_mid = ttk.Frame(self.root, padding=8)
        frm_mid.grid(row=3, column=0, sticky="ew")
        self.lbl_secret = ttk.Label(frm_mid, text="")
        self.lbl_secret.grid(row=0, column=0, sticky="w")
        self.entry_secret = ttk.Entry(frm_mid, width=60)
        self.entry_secret.grid(row=0, column=1, sticky="ew", padx=6)

        self.lbl_method = ttk.Label(frm_mid, text="")
        self.lbl_method.grid(row=1, column=0, sticky="w", pady=(6,0))
        self.cmb_method = ttk.Combobox(frm_mid, textvariable=self.method, state="readonly", width=20)
        self.cmb_method.grid(row=1, column=1, sticky="w", padx=6, pady=(6,0))
        self.cmb_method.bind("<<ComboboxSelected>>", lambda e: self.update_capacity_label())

        # --- Botones de acción ---
        frm_buttons = ttk.Frame(self.root, padding=8)
        frm_buttons.grid(row=4, column=0, sticky="ew")
        self.btn_extract_text = ttk.Button(frm_buttons, text="", command=self.action_extract_text)
        self.btn_extract_text.grid(row=0, column=0, padx=4)
        self.btn_embed = ttk.Button(frm_buttons, text="", command=self.action_embed)
        self.btn_embed.grid(row=0, column=1, padx=4)
        self.btn_extract_msg = ttk.Button(frm_buttons, text="", command=self.action_extract_message)
        self.btn_extract_msg.grid(row=0, column=2, padx=4)
        self.btn_save = ttk.Button(frm_buttons, text="", command=self.action_save_pdf)
        self.btn_save.grid(row=0, column=3, padx=4)

        # --- Etiqueta de capacidad ---
        self.capacity_var = tk.StringVar(value="")
        ttk.Label(self.root, textvariable=self.capacity_var).grid(row=5, column=0, sticky="w", padx=8, pady=(0,6))

        # --- Área de registro ---
        self.lbl_log = ttk.Label(self.root, text="")
        self.lbl_log.grid(row=6, column=0, sticky="w", padx=8)
        self.txt_log = scrolledtext.ScrolledText(self.root, wrap="word", height=8, state="disabled")
        self.txt_log.grid(row=7, column=0, sticky="nsew", padx=8, pady=(0,8))
        self.root.rowconfigure(7, weight=0)

        # --- Marco inferior: idioma y fuente ---
        frm_bottom = ttk.Frame(self.root, padding=8)
        frm_bottom.grid(row=8, column=0, sticky="ew")
        self.lbl_lang = ttk.Label(frm_bottom, text="")
        self.lbl_lang.grid(row=0, column=0, sticky="w")
        self.lang_combo = ttk.Combobox(frm_bottom, textvariable=self.lang, values=["es","en","ru"], width=6, state="readonly")
        self.lang_combo.grid(row=0, column=1, sticky="w", padx=6)

        self.lbl_font = ttk.Label(frm_bottom, text="Font:")   # estático, no necesita traducción
        self.lbl_font.grid(row=0, column=2, sticky="e", padx=(20,4))
        self.entry_font = ttk.Entry(frm_bottom, width=30)
        self.entry_font.insert(0, self.font_path)
        self.entry_font.grid(row=0, column=3, sticky="w")
        self.btn_browse_font = ttk.Button(frm_bottom, text="Browse", command=self.browse_font)  # estático
        self.btn_browse_font.grid(row=0, column=4, sticky="w", padx=6)

    def _apply_language(self):
        """Aplica todos los textos dependientes del idioma actual."""
        self.root.title(L.msg("app_title"))

        self.lbl_file.config(text=L.msg("lbl_file"))
        self.btn_open.config(text=L.msg("btn_open"))
        self.lbl_carrier.config(text=L.msg("lbl_carrier"))
        self.lbl_secret.config(text=L.msg("lbl_secret"))
        self.lbl_method.config(text=L.msg("lbl_method"))

        self.btn_extract_text.config(text=L.msg("btn_extract_text"))
        self.btn_embed.config(text=L.msg("btn_embed"))
        self.btn_extract_msg.config(text=L.msg("btn_extract_msg"))
        self.btn_save.config(text=L.msg("btn_save"))

        self.lbl_log.config(text=L.msg("log_area_title"))
        self.lbl_lang.config(text=L.msg("lang_selector"))

        # Métodos (Combobox)
        self.cmb_method["values"] = [
            L.msg("method_homoglyph"),
            L.msg("method_spaces"),
            L.msg("method_zero_width"),
            L.msg("method_hybrid")
        ]
        current = self.method.get()
        if current not in self.cmb_method["values"]:
            self.method.set(self.cmb_method["values"][0])

        self.update_capacity_label()

    def _bind_events(self):
        self.lang_combo.bind("<<ComboboxSelected>>", lambda e: self.change_language())

    # ---------- UI actions ----------
    def log(self, *args):
        self.txt_log.configure(state="normal")
        self.txt_log.insert("end", " ".join(str(a) for a in args) + "\n")
        self.txt_log.see("end")
        self.txt_log.configure(state="disabled")

    def change_language(self):
        code = self.lang.get()
        try:
            L.set_lang(code)
        except Exception:
            messagebox.showerror("Error", f"Unsupported language: {code}")
            return
        self._apply_language()
        self.log(f"[LANG] {code}")

    def browse_font(self):
        p = filedialog.askopenfilename(title="Select font file", filetypes=[("TTF files","*.ttf"),("All files","*.*")])
        if p:
            self.font_path = p
            self.entry_font.delete(0, "end")
            self.entry_font.insert(0, p)
            self.log("Font set to", p)

    def open_pdf(self):
        path = filedialog.askopenfilename(title="Open PDF", filetypes=[("PDF files","*.pdf")])
        if not path:
            return
        self.pdf_path = path
        self.entry_file.delete(0, "end")
        self.entry_file.insert(0, path)
        self.log("Opened PDF:", path)

    def action_extract_text(self):
        if not self.pdf_path:
            messagebox.showwarning(L.msg("warning_no_pdf"), L.msg("warning_no_pdf"))
            return
        try:
            self.carrier_text = extract_text_from_pdf(self.pdf_path)
            # Normalización crucial: reemplazar saltos de línea por espacios
            self.carrier_text = self.carrier_text.replace('\n', ' ')
            self.txt_carrier.delete("1.0", "end")
            self.txt_carrier.insert("1.0", self.carrier_text)
            self.log(L.msg("info_extracted"))
            self.update_capacity_label()
        except Exception as e:
            self.log(L.msg("error_extract"), str(e))
            messagebox.showerror(L.msg("error_extract"), str(e))

    def update_capacity_label(self):
        text = self.txt_carrier.get("1.0", "end")
        hg = get_homoglyph_capacity(text)
        sp = get_space_capacity(text)
        zw = get_zw_capacity(text)
        self.capacity_var.set(L.msg("capacity_label", hg, sp, zw))

    def action_embed(self):
        text = self.txt_carrier.get("1.0", "end").rstrip("\n")
        if not text.strip():
            messagebox.showwarning(L.msg("warning_no_carrier"), L.msg("warning_no_carrier"))
            return
        secret = self.entry_secret.get()
        if not secret:
            messagebox.showwarning(L.msg("warning_no_message"), L.msg("warning_no_message"))
            return

        # CAMBIO MÍNIMO 1
        method_display = self.cmb_method.get()

        method_map = {
            L.msg("method_homoglyph"): "homoglyph",
            L.msg("method_spaces"): "spaces",
            L.msg("method_zero_width"): "zero-width",
            L.msg("method_hybrid"): "hybrid",
        }
        internal_method = method_map.get(method_display, "homoglyph")

        try:
            stego = embed_message(text, secret, internal_method, debug=DEBUG)
            self.txt_carrier.delete("1.0", "end")
            self.txt_carrier.insert("1.0", stego)
            self.carrier_text = stego
            self.log(L.msg("info_embedded"))
            self.update_capacity_label()
            messagebox.showinfo("", L.msg("info_embedded"))
        except Exception as e:
            self.log(L.msg("error_embed"), str(e))
            messagebox.showerror(L.msg("error_embed"), str(e))

    def action_save_pdf(self):
        if not self.carrier_text:
            messagebox.showwarning(L.msg("warning_no_carrier"), L.msg("warning_no_carrier"))
            return
        out = filedialog.asksaveasfilename(defaultextension=".pdf", filetypes=[("PDF files","*.pdf")])
        if not out:
            return
        font_path = self.entry_font.get() or self.font_path
        try:
            save_text_to_pdf(self.carrier_text, out, font_path=font_path)
            self.log(L.msg("info_saved"))
            messagebox.showinfo("", L.msg("info_saved"))
        except Exception as e:
            self.log(L.msg("error_save"), str(e))
            messagebox.showerror(L.msg("error_save"), str(e))

    def action_extract_message(self):
        text = self.txt_carrier.get("1.0", "end").rstrip("\n")
        if not text.strip():
            messagebox.showwarning(L.msg("warning_no_carrier"), L.msg("warning_no_carrier"))
            return

        # CAMBIO MÍNIMO 2
        method_display = self.cmb_method.get()

        method_map = {
            L.msg("method_homoglyph"): "homoglyph",
            L.msg("method_spaces"): "spaces",
            L.msg("method_zero_width"): "zero-width",
            L.msg("method_hybrid"): "hybrid",
        }
        internal_method = method_map.get(method_display, "homoglyph")

        # BLOQUE TRY/EXCEPT CORREGIDO
        try:
            secret = extract_message(text, internal_method, debug=DEBUG)
            self.log(L.msg("info_extracting", internal_method))
            messagebox.showinfo(L.msg("msg_extracted_title"), secret)
        except Exception as e:
            self.log(L.msg("error_extract_msg"), str(e))
            messagebox.showerror(L.msg("error_extract_msg"), str(e))

def main():
    root = tk.Tk()
    app = StegoGUI(root)
    root.geometry("900x700")
    root.mainloop()

if __name__ == "__main__":
    main()
