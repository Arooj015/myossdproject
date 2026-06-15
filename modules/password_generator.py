import tkinter as tk
from tkinter import ttk
import secrets
import string


class PasswordGeneratorFrame(ttk.Frame):
    """Generate cryptographically strong random passwords using the
    `secrets` module (CSPRNG), with selectable character classes."""

    def __init__(self, parent, log_callback):
        super().__init__(parent)
        self.log_callback = log_callback

        main_container = ttk.Frame(self, padding=25)
        main_container.pack(fill="both", expand=True)

        ttk.Label(
            main_container,
            text="Secure Random Password Generator",
            font=("Arial", 14, "bold"),
        ).pack(pady=5)
        ttk.Label(
            main_container,
            text="Build a high-entropy password from a cryptographic random source:",
        ).pack(pady=5)

        controls = ttk.LabelFrame(main_container, text=" Options ", padding=12)
        controls.pack(fill="x", pady=10)

        length_row = ttk.Frame(controls)
        length_row.pack(fill="x", pady=4)
        ttk.Label(length_row, text="Length:").pack(side="left")
        self.length_var = tk.IntVar(value=16)
        self.length_scale = ttk.Scale(
            length_row,
            from_=6,
            to=64,
            orient="horizontal",
            command=self._on_length_change,
        )
        self.length_scale.set(16)
        self.length_scale.pack(side="left", fill="x", expand=True, padx=8)
        self.length_label = ttk.Label(length_row, text="16", width=3)
        self.length_label.pack(side="left")

        self.use_lower = tk.BooleanVar(value=True)
        self.use_upper = tk.BooleanVar(value=True)
        self.use_digits = tk.BooleanVar(value=True)
        self.use_symbols = tk.BooleanVar(value=True)

        ttk.Checkbutton(controls, text="Lowercase (a-z)", variable=self.use_lower).pack(
            anchor="w"
        )
        ttk.Checkbutton(controls, text="Uppercase (A-Z)", variable=self.use_upper).pack(
            anchor="w"
        )
        ttk.Checkbutton(controls, text="Digits (0-9)", variable=self.use_digits).pack(
            anchor="w"
        )
        ttk.Checkbutton(
            controls, text="Symbols (!@#$...)", variable=self.use_symbols
        ).pack(anchor="w")

        button_row = ttk.Frame(main_container)
        button_row.pack(pady=8)
        ttk.Button(button_row, text="Generate Password", command=self.generate).pack(
            side="left", padx=4
        )
        ttk.Button(button_row, text="Copy", command=self.copy).pack(side="left", padx=4)

        result_frame = ttk.LabelFrame(
            main_container, text=" Generated Password ", padding=12
        )
        result_frame.pack(fill="x", pady=10)
        self.result_var = tk.StringVar()
        ttk.Entry(
            result_frame,
            textvariable=self.result_var,
            font=("Courier", 13, "bold"),
            state="readonly",
        ).pack(fill="x")
        self.entropy_label = ttk.Label(result_frame, text="")
        self.entropy_label.pack(anchor="w", pady=(6, 0))

    def _on_length_change(self, value):
        length = int(float(value))
        self.length_var.set(length)
        self.length_label.config(text=str(length))

    def _build_pool(self):
        pool = ""
        if self.use_lower.get():
            pool += string.ascii_lowercase
        if self.use_upper.get():
            pool += string.ascii_uppercase
        if self.use_digits.get():
            pool += string.digits
        if self.use_symbols.get():
            pool += "!@#$%^&*()-_=+[]{};:,.<>?"
        return pool

    def generate(self):
        pool = self._build_pool()
        if not pool:
            self.result_var.set("")
            self.entropy_label.config(text="Select at least one character set.")
            self.log_callback("Password generation aborted: no character set selected.")
            return

        length = self.length_var.get()
        password = "".join(secrets.choice(pool) for _ in range(length))
        self.result_var.set(password)

        import math

        bits = length * math.log2(len(pool))
        self.entropy_label.config(
            text=f"Approximate entropy: {bits:.1f} bits  (pool size {len(pool)})"
        )
        self.log_callback(
            f"Generated {length}-char password (~{bits:.0f} bits entropy)."
        )

    def copy(self):
        value = self.result_var.get()
        if not value:
            return
        self.clipboard_clear()
        self.clipboard_append(value)
        self.log_callback("Generated password copied to clipboard.")
