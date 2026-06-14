import tkinter as tk
from tkinter import ttk, messagebox
import hashlib


class HashGeneratorFrame(ttk.Frame):
    """Compute one-way cryptographic digests (MD5, SHA-1, SHA-256, SHA-512)
    for an arbitrary text input."""

    ALGORITHMS = ("md5", "sha1", "sha256", "sha512")

    def __init__(self, parent, log_callback):
        super().__init__(parent)
        self.log_callback = log_callback

        main_container = ttk.Frame(self, padding=25)
        main_container.pack(fill="both", expand=True)

        ttk.Label(
            main_container,
            text="One-Way Cryptographic Hash Engine",
            font=("Arial", 14, "bold"),
        ).pack(pady=5)
        ttk.Label(
            main_container,
            text="Provide cleartext input data to compute verification digests:",
        ).pack(pady=5)

        self.entry = ttk.Entry(main_container, width=65, font=("Arial", 10))
        self.entry.pack(pady=10)
        self.entry.bind("<Return>", lambda _e: self.generate())

        button_row = ttk.Frame(main_container)
        button_row.pack(pady=5)
        ttk.Button(button_row, text="Generate Digests", command=self.generate).pack(
            side="left", padx=4
        )
        ttk.Button(button_row, text="Copy SHA-256", command=self.copy_sha256).pack(
            side="left", padx=4
        )
        ttk.Button(button_row, text="Clear", command=self.clear).pack(
            side="left", padx=4
        )

        output_container = ttk.LabelFrame(
            main_container, text=" Computed Hexadecimal Message Digests ", padding=10
        )
        output_container.pack(fill="both", expand=True, pady=10)

        self.output = tk.Text(
            output_container, font=("Courier", 10), background="#F9F9F9", relief="flat"
        )
        self.output.pack(fill="both", expand=True)

        self._last_digests = {}

    def generate(self):
        raw = self.entry.get()
        if not raw:
            messagebox.showwarning("Hash Engine", "Please enter some text first.")
            return

        txt = raw.encode("utf-8")
        self._last_digests = {
            algo: hashlib.new(algo, txt).hexdigest() for algo in self.ALGORITHMS
        }

        self.output.delete("1.0", tk.END)
        formatted_result = (
            f" [MD5 HASH SIGNATURE]\n {self._last_digests['md5']}\n\n"
            f" [SHA-1 HASH SIGNATURE]\n {self._last_digests['sha1']}\n\n"
            f" [SHA-256 INTEGRITY METRIC]\n {self._last_digests['sha256']}\n\n"
            f" [SHA-512 INTEGRITY METRIC]\n {self._last_digests['sha512']}"
        )
        self.output.insert(tk.END, formatted_result)
        self.log_callback(
            f"Hash engine computed {len(self.ALGORITHMS)} digests for "
            f"{len(txt)}-byte input."
        )

    def copy_sha256(self):
        if not self._last_digests:
            messagebox.showinfo("Hash Engine", "Generate a digest first.")
            return
        self.clipboard_clear()
        self.clipboard_append(self._last_digests["sha256"])
        self.log_callback("SHA-256 digest copied to clipboard.")

    def clear(self):
        self.entry.delete(0, tk.END)
        self.output.delete("1.0", tk.END)
        self._last_digests = {}
        self.log_callback("Hash engine input/output cleared.")
