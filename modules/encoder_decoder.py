import tkinter as tk
from tkinter import ttk, messagebox
import base64
import urllib.parse
import binascii


class EncoderDecoderFrame(ttk.Frame):
    """Encode/decode text between common transport formats:
    Base64, Base32, Hexadecimal and URL percent-encoding."""

    SCHEMES = ("Base64", "Base32", "Hex", "URL")

    def __init__(self, parent, log_callback):
        super().__init__(parent)
        self.log_callback = log_callback

        main_container = ttk.Frame(self, padding=25)
        main_container.pack(fill="both", expand=True)

        ttk.Label(
            main_container,
            text="Data Encoder / Decoder",
            font=("Arial", 14, "bold"),
        ).pack(pady=5)
        ttk.Label(
            main_container,
            text="Transform text between common encoding schemes:",
        ).pack(pady=5)

        option_row = ttk.Frame(main_container)
        option_row.pack(fill="x", pady=6)
        ttk.Label(option_row, text="Scheme:").pack(side="left")
        self.scheme_var = tk.StringVar(value=self.SCHEMES[0])
        ttk.Combobox(
            option_row,
            textvariable=self.scheme_var,
            values=self.SCHEMES,
            state="readonly",
            width=12,
        ).pack(side="left", padx=8)

        ttk.Label(main_container, text="Input:").pack(anchor="w")
        self.input_text = tk.Text(main_container, height=5, font=("Courier", 10))
        self.input_text.pack(fill="both", expand=True, pady=(0, 8))

        button_row = ttk.Frame(main_container)
        button_row.pack(pady=4)
        ttk.Button(button_row, text="Encode", command=self.encode).pack(
            side="left", padx=4
        )
        ttk.Button(button_row, text="Decode", command=self.decode).pack(
            side="left", padx=4
        )
        ttk.Button(button_row, text="Swap", command=self.swap).pack(side="left", padx=4)
        ttk.Button(button_row, text="Clear", command=self.clear).pack(
            side="left", padx=4
        )

        ttk.Label(main_container, text="Output:").pack(anchor="w")
        self.output_text = tk.Text(
            main_container, height=5, font=("Courier", 10), background="#F9F9F9"
        )
        self.output_text.pack(fill="both", expand=True)

    def _get_input(self):
        return self.input_text.get("1.0", tk.END).rstrip("\n")

    def _set_output(self, value):
        self.output_text.delete("1.0", tk.END)
        self.output_text.insert(tk.END, value)

    def encode(self):
        scheme = self.scheme_var.get()
        data = self._get_input().encode("utf-8")
        try:
            if scheme == "Base64":
                result = base64.b64encode(data).decode("ascii")
            elif scheme == "Base32":
                result = base64.b32encode(data).decode("ascii")
            elif scheme == "Hex":
                result = binascii.hexlify(data).decode("ascii")
            else:  # URL
                result = urllib.parse.quote(self._get_input())
        except Exception as exc:  # pragma: no cover - defensive
            messagebox.showerror("Encode error", str(exc))
            return
        self._set_output(result)
        self.log_callback(f"{scheme} encode: {len(data)} bytes in.")

    def decode(self):
        scheme = self.scheme_var.get()
        raw = self._get_input()
        try:
            if scheme == "Base64":
                result = base64.b64decode(raw).decode("utf-8", errors="replace")
            elif scheme == "Base32":
                result = base64.b32decode(raw).decode("utf-8", errors="replace")
            elif scheme == "Hex":
                result = binascii.unhexlify(raw.strip()).decode(
                    "utf-8", errors="replace"
                )
            else:  # URL
                result = urllib.parse.unquote(raw)
        except (binascii.Error, ValueError) as exc:
            messagebox.showerror("Decode error", f"Invalid {scheme} input: {exc}")
            return
        self._set_output(result)
        self.log_callback(f"{scheme} decode succeeded.")

    def swap(self):
        current_output = self.output_text.get("1.0", tk.END).rstrip("\n")
        self.input_text.delete("1.0", tk.END)
        self.input_text.insert(tk.END, current_output)
        self.output_text.delete("1.0", tk.END)
        self.log_callback("Swapped encoder output back into input.")

    def clear(self):
        self.input_text.delete("1.0", tk.END)
        self.output_text.delete("1.0", tk.END)
        self.log_callback("Encoder input/output cleared.")
