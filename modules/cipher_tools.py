import tkinter as tk
from tkinter import ttk, messagebox
import string


class CipherToolsFrame(ttk.Frame):
    """Classical substitution ciphers for educational use:
    Caesar shift and Vigenere keyword cipher."""

    def __init__(self, parent, log_callback):
        super().__init__(parent)
        self.log_callback = log_callback

        main_container = ttk.Frame(self, padding=25)
        main_container.pack(fill="both", expand=True)

        ttk.Label(
            main_container,
            text="Classical Cipher Workbench",
            font=("Arial", 14, "bold"),
        ).pack(pady=5)
        ttk.Label(
            main_container,
            text="Encrypt or decrypt text with classical substitution ciphers:",
        ).pack(pady=5)

        option_row = ttk.Frame(main_container)
        option_row.pack(fill="x", pady=6)

        ttk.Label(option_row, text="Cipher:").pack(side="left")
        self.cipher_var = tk.StringVar(value="Caesar")
        cipher_box = ttk.Combobox(
            option_row,
            textvariable=self.cipher_var,
            values=("Caesar", "Vigenere"),
            state="readonly",
            width=10,
        )
        cipher_box.pack(side="left", padx=8)
        cipher_box.bind("<<ComboboxSelected>>", self._on_cipher_change)

        self.key_label = ttk.Label(option_row, text="Shift:")
        self.key_label.pack(side="left", padx=(12, 2))
        self.key_var = tk.StringVar(value="3")
        self.key_entry = ttk.Entry(option_row, textvariable=self.key_var, width=14)
        self.key_entry.pack(side="left")

        ttk.Label(main_container, text="Input:").pack(anchor="w")
        self.input_text = tk.Text(main_container, height=5, font=("Courier", 10))
        self.input_text.pack(fill="both", expand=True, pady=(0, 8))

        button_row = ttk.Frame(main_container)
        button_row.pack(pady=4)
        ttk.Button(button_row, text="Encrypt", command=self.encrypt).pack(
            side="left", padx=4
        )
        ttk.Button(button_row, text="Decrypt", command=self.decrypt).pack(
            side="left", padx=4
        )
        ttk.Button(button_row, text="Clear", command=self.clear).pack(
            side="left", padx=4
        )

        ttk.Label(main_container, text="Output:").pack(anchor="w")
        self.output_text = tk.Text(
            main_container, height=5, font=("Courier", 10), background="#F9F9F9"
        )
        self.output_text.pack(fill="both", expand=True)

    def _on_cipher_change(self, _event=None):
        if self.cipher_var.get() == "Caesar":
            self.key_label.config(text="Shift:")
            self.key_var.set("3")
        else:
            self.key_label.config(text="Keyword:")
            self.key_var.set("KEY")

    def _get_input(self):
        return self.input_text.get("1.0", tk.END).rstrip("\n")

    def _set_output(self, value):
        self.output_text.delete("1.0", tk.END)
        self.output_text.insert(tk.END, value)

    # -- Caesar --------------------------------------------------------
    @staticmethod
    def _caesar(text, shift):
        result = []
        for ch in text:
            if ch.isupper():
                result.append(chr((ord(ch) - 65 + shift) % 26 + 65))
            elif ch.islower():
                result.append(chr((ord(ch) - 97 + shift) % 26 + 97))
            else:
                result.append(ch)
        return "".join(result)

    # -- Vigenere ------------------------------------------------------
    @staticmethod
    def _vigenere(text, keyword, decrypt=False):
        keyword = [c for c in keyword.upper() if c in string.ascii_uppercase]
        if not keyword:
            raise ValueError("Keyword must contain at least one letter.")
        result = []
        ki = 0
        for ch in text:
            if ch.isalpha():
                shift = ord(keyword[ki % len(keyword)]) - 65
                if decrypt:
                    shift = -shift
                base = 65 if ch.isupper() else 97
                result.append(chr((ord(ch) - base + shift) % 26 + base))
                ki += 1
            else:
                result.append(ch)
        return "".join(result)

    def _run(self, decrypt):
        text = self._get_input()
        if not text:
            messagebox.showwarning("Cipher", "Enter some text first.")
            return
        try:
            if self.cipher_var.get() == "Caesar":
                shift = int(self.key_var.get())
                if decrypt:
                    shift = -shift
                output = self._caesar(text, shift)
            else:
                output = self._vigenere(text, self.key_var.get(), decrypt=decrypt)
        except ValueError as exc:
            messagebox.showerror("Cipher error", str(exc))
            return
        self._set_output(output)
        action = "Decrypted" if decrypt else "Encrypted"
        self.log_callback(f"{action} {len(text)} chars with {self.cipher_var.get()}.")

    def encrypt(self):
        self._run(decrypt=False)

    def decrypt(self):
        self._run(decrypt=True)

    def clear(self):
        self.input_text.delete("1.0", tk.END)
        self.output_text.delete("1.0", tk.END)
        self.log_callback("Cipher workbench cleared.")
