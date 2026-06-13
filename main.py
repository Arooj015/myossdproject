"""SecureKit — a desktop security & cryptography toolkit.

Application shell: builds the main window, a placeholder for the tool
tabs, and the shared activity log used by every tool.

Run with:  python main.py
"""

import tkinter as tk
from tkinter import ttk
from datetime import datetime

APP_TITLE = "SecureKit — Security & Cryptography Toolkit"
APP_VERSION = "0.1.0"


class SecureKitApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title(APP_TITLE)
        self.geometry("760x680")
        self.minsize(680, 600)

        self._configure_style()
        self._build_header()
        self._build_log()
        self._build_tabs()

        self.log("SecureKit started.")

    def _configure_style(self):
        style = ttk.Style(self)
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
        # Tool tabs are added in later iterations.
        self.notebook = ttk.Notebook(self)
        self.notebook.pack(fill="both", expand=True, padx=10, pady=10)
        placeholder = ttk.Frame(self.notebook, padding=40)
        ttk.Label(
            placeholder,
            text="Tools coming soon...",
            font=("Arial", 12, "italic"),
        ).pack()
        self.notebook.add(placeholder, text="Home")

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
