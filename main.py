import sys
import argparse
import logging
import tkinter as tk
from tkinter import messagebox

from gui import StegoGUI

logger = logging.getLogger(__name__)
logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s: %(message)s")

def run_gui():
    try:
        root = tk.Tk()
        root.title("StegoText by Joel Chimbo")
        app = StegoGUI(root)
        root.mainloop()
    except Exception as e:
        logger.exception("Error crítico al iniciar la GUI")
        try:
            messagebox.showerror("Error crítico", str(e))
        except Exception:
            print("Error crítico:", e, file=sys.stderr)
        sys.exit(1)

def main(argv=None):
    parser = argparse.ArgumentParser(description="StegoText - interfaz para esteganografía en PDFs")
    parser.add_argument("--nogui", action="store_true", help="Ejecutar sin GUI (modo CLI)")
    args = parser.parse_args(argv)

    if args.nogui:
        logger.info("Modo CLI no implementado en este script. Usa la GUI.")
        return

    run_gui()

if __name__ == "__main__":
    main()
