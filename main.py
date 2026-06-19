"""SecureKit — a desktop security & cryptography toolkit.

Final-year project (OSSD). A single Tkinter application that bundles
several everyday security utilities behind a tabbed interface:

  * Hash engine        — MD5 / SHA-1 / SHA-256 / SHA-512 digests
  * Password generator — CSPRNG-backed random passwords
  * Encoder / decoder  — Base64 / Base32 / Hex / URL
  * Cipher workbench    — Caesar & Vigenere classical ciphers
  * Strength analyzer  — live password strength scoring

Every tool reports what it does into a shared activity log so the
session is fully auditable.

Run with:  python main.py
"""

import tkinter as tk
from tkinter import ttk
from datetime import datetime

from modules import (
    HashGeneratorFrame,
    PasswordGeneratorFrame,
    EncoderDecoderFrame,
    CipherToolsFrame,
    PasswordStrengthFrame,
)

APP_TITLE = "SecureKit — Security & Cryptography Toolkit"
APP_VERSION = "1.0.0"


class SecureKitApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title(APP_TITLE)
        self.geometry("760x680")
        self.minsize(680, 600)

        self._configure_style()
        self._build_header()
        self._build_log()  # log must exist before tabs use the callback
        self._build_tabs()

        self.log("SecureKit started. Select a tool tab to begin.")

    def _configure_style(self):
        style = ttk.Style(self)
        # 'clam' is available on all platforms and themes cleanly.
        try:
            style.theme_use("clam")
        except tk.TclError:
            pass
        style.configure("TButton", padding=6)
        style.configure("Header.TLabel", font=("Arial", 18, "bold"))

    def _build_header(self):
        header = ttk.Frame(self, padding=(15, 12, 15, 0))
        header.pack(fill="x")
        ttk.Label(header, text="SecureKit", style="Header.TLabel").pack(side="left")
        ttk.Label(header, text=f"v{APP_VERSION}", foreground="#777").pack(
            side="left", padx=8, pady=(8, 0)
        )

    def _build_tabs(self):
        notebook = ttk.Notebook(self)
        notebook.pack(fill="both", expand=True, padx=10, pady=10)

        tabs = [
            ("Hash Engine", HashGeneratorFrame),
            ("Password Gen", PasswordGeneratorFrame),
            ("Encoder", EncoderDecoderFrame),
            ("Ciphers", CipherToolsFrame),
            ("Strength", PasswordStrengthFrame),
        ]
        for label, frame_cls in tabs:
            frame = frame_cls(notebook, self.log)
            notebook.add(frame, text=label)

    def _build_log(self):
        log_frame = ttk.LabelFrame(self, text=" Activity Log ", padding=6)
        log_frame.pack(fill="x", padx=10, pady=(0, 10))

        self.log_text = tk.Text(
            log_frame,
            height=6,
            font=("Courier", 9),
            background="#1e1e1e",
            foreground="#d4d4d4",
            relief="flat",
            state="disabled",
        )
        self.log_text.pack(side="left", fill="both", expand=True)

        scrollbar = ttk.Scrollbar(log_frame, command=self.log_text.yview)
        scrollbar.pack(side="right", fill="y")
        self.log_text.config(yscrollcommand=scrollbar.set)

    def log(self, message):
        """Append a timestamped line to the shared activity log."""
        timestamp = datetime.now().strftime("%H:%M:%S")
        self.log_text.config(state="normal")
        self.log_text.insert(tk.END, f"[{timestamp}] {message}\n")
        self.log_text.see(tk.END)
        self.log_text.config(state="disabled")


def main():
    app = SecureKitApp()
    app.mainloop()


if __name__ == "__main__":
    main()
