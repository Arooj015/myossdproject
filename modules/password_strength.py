import tkinter as tk
from tkinter import ttk
import re
import math


class PasswordStrengthFrame(ttk.Frame):
    """Estimate password strength from length, character variety and
    common-pattern penalties. Live feedback as the user types."""

    COMMON = {
        "password",
        "123456",
        "qwerty",
        "admin",
        "letmein",
        "welcome",
        "iloveyou",
        "12345678",
    }

    def __init__(self, parent, log_callback):
        super().__init__(parent)
        self.log_callback = log_callback

        main_container = ttk.Frame(self, padding=25)
        main_container.pack(fill="both", expand=True)

        ttk.Label(
            main_container,
            text="Password Strength Analyzer",
            font=("Arial", 14, "bold"),
        ).pack(pady=5)
        ttk.Label(
            main_container,
            text="Type a password to evaluate its resistance to guessing:",
        ).pack(pady=5)

        self.show_var = tk.BooleanVar(value=False)
        self.pw_var = tk.StringVar()
        self.pw_var.trace_add("write", lambda *_: self.evaluate())

        entry_row = ttk.Frame(main_container)
        entry_row.pack(fill="x", pady=10)
        self.entry = ttk.Entry(
            entry_row, textvariable=self.pw_var, show="*", font=("Courier", 12)
        )
        self.entry.pack(side="left", fill="x", expand=True)
        ttk.Checkbutton(
            entry_row, text="Show", variable=self.show_var, command=self._toggle_show
        ).pack(side="left", padx=8)

        self.bar = ttk.Progressbar(main_container, maximum=100, length=300)
        self.bar.pack(fill="x", pady=8)

        self.verdict = ttk.Label(main_container, text="", font=("Arial", 12, "bold"))
        self.verdict.pack(anchor="w")

        feedback_frame = ttk.LabelFrame(
            main_container, text=" Analysis ", padding=12
        )
        feedback_frame.pack(fill="both", expand=True, pady=10)
        self.feedback = tk.Text(
            feedback_frame, height=8, font=("Courier", 10), background="#F9F9F9"
        )
        self.feedback.pack(fill="both", expand=True)

    def _toggle_show(self):
        self.entry.config(show="" if self.show_var.get() else "*")

    def _charset_size(self, pw):
        size = 0
        if re.search(r"[a-z]", pw):
            size += 26
        if re.search(r"[A-Z]", pw):
            size += 26
        if re.search(r"\d", pw):
            size += 10
        if re.search(r"[^a-zA-Z0-9]", pw):
            size += 32
        return size

    def evaluate(self):
        pw = self.pw_var.get()
        self.feedback.delete("1.0", tk.END)
        if not pw:
            self.bar["value"] = 0
            self.verdict.config(text="")
            return

        notes = []
        charset = self._charset_size(pw)
        entropy = len(pw) * math.log2(charset) if charset else 0

        score = 0
        if len(pw) >= 8:
            score += 25
        else:
            notes.append("Too short — use at least 8 characters.")
        if len(pw) >= 12:
            score += 15
        if re.search(r"[a-z]", pw) and re.search(r"[A-Z]", pw):
            score += 15
        else:
            notes.append("Mix uppercase and lowercase letters.")
        if re.search(r"\d", pw):
            score += 15
        else:
            notes.append("Add digits.")
        if re.search(r"[^a-zA-Z0-9]", pw):
            score += 20
        else:
            notes.append("Add symbols for more entropy.")
        if re.search(r"(.)\1\1", pw):
            score -= 10
            notes.append("Avoid repeating the same character 3+ times.")
        if pw.lower() in self.COMMON:
            score = 5
            notes.append("This is a very common password — never use it.")

        score = max(0, min(100, score))
        self.bar["value"] = score

        if score >= 80:
            verdict, color = "Strong", "#1b8a3a"
        elif score >= 55:
            verdict, color = "Moderate", "#b8860b"
        else:
            verdict, color = "Weak", "#c0392b"
        self.verdict.config(text=f"{verdict}  ({score}/100)", foreground=color)

        report = [
            f"Length            : {len(pw)} characters",
            f"Character pool    : {charset}",
            f"Estimated entropy : {entropy:.1f} bits",
            "",
            "Suggestions:" if notes else "No issues detected. Looks solid.",
        ]
        report.extend(f"  - {n}" for n in notes)
        self.feedback.insert(tk.END, "\n".join(report))
