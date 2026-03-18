"""Secure password generator GUI.

Audited/improved version of the original script.
"""

from __future__ import annotations

import secrets
import string
from dataclasses import dataclass

try:
    import tkinter as tk
    from tkinter import font, messagebox
except ModuleNotFoundError:  # pragma: no cover - depends on system Tk install
    tk = None
    font = None
    messagebox = None


@dataclass(frozen=True)
class PasswordOptions:
    length: int = 16
    include_upper: bool = True
    include_lower: bool = True
    include_digits: bool = True
    include_symbols: bool = True


def _char_pools(options: PasswordOptions) -> list[str]:
    pools: list[str] = []
    if options.include_upper:
        pools.append(string.ascii_uppercase)
    if options.include_lower:
        pools.append(string.ascii_lowercase)
    if options.include_digits:
        pools.append(string.digits)
    if options.include_symbols:
        pools.append(string.punctuation)
    return pools


def generate_secure_password(options: PasswordOptions) -> str:
    """Generate a cryptographically secure password.

    Guarantees at least one character from each selected character class
    when password length allows it.
    """

    pools = _char_pools(options)
    if not pools:
        raise ValueError("Please select at least one character type.")
    if options.length <= 0:
        raise ValueError("Password length must be greater than zero.")
    if options.length < len(pools):
        raise ValueError(
            "Password length is too short for the selected character types."
        )

    # Ensure at least one char from each selected pool, then fill remaining.
    required = [secrets.choice(pool) for pool in pools]
    all_chars = "".join(pools)
    remaining = [secrets.choice(all_chars) for _ in range(options.length - len(required))]

    password_chars = required + remaining

    # Fisher-Yates shuffle using cryptographically secure randomness.
    for i in range(len(password_chars) - 1, 0, -1):
        j = secrets.randbelow(i + 1)
        password_chars[i], password_chars[j] = password_chars[j], password_chars[i]

    return "".join(password_chars)


class PasswordGenerator:
    def __init__(self):
        if tk is None:
            raise RuntimeError(
                "Tkinter is not available in this Python environment. "
                "Install Python with Tk support to run the GUI."
            )

        self.root = tk.Tk()
        self.root.title("🔐 Secure Password Generator")
        self.root.resizable(False, False)

        font_style = font.Font(family="Segoe UI", size=14, weight="bold")

        main_frame = tk.Frame(self.root, bg="#f0f0f0")
        main_frame.pack(pady=20)

        title_label = tk.Label(
            main_frame,
            text="Secure Password Generator",
            font=font_style,
            fg="#333",
            bg="#f0f0f0",
        )
        title_label.pack()

        self.length_var = tk.IntVar(value=16)
        self.length_label = tk.Label(
            main_frame,
            text=f"Password Length: {self.length_var.get()} characters",
            bg="#f0f0f0",
        )
        self.length_label.pack(pady=5)

        self.length_slider = tk.Scale(
            main_frame,
            from_=8,
            to=64,
            orient=tk.HORIZONTAL,
            variable=self.length_var,
            command=self.update_preview,
            bg="#f0f0f0",
            highlightthickness=0,
        )
        self.length_slider.pack()

        self.preview_label = tk.Label(
            main_frame,
            text="",
            font=("Consolas", 18, "bold"),
            fg="#007acc",
            bg="#f0f0f0",
        )
        self.preview_label.pack(pady=15)

        copy_btn = tk.Button(
            main_frame,
            text="📋 Copy to Clipboard",
            command=self.copy_password,
            bg="#4CAF50",
            fg="white",
            font=("Arial", 12, "bold"),
            relief=tk.FLAT,
            activebackground="#388E3C",
            activeforeground="white",
        )
        copy_btn.pack(pady=5)

        settings_frame = tk.Frame(main_frame, bg="#fff")
        settings_frame.pack(fill=tk.X, padx=20)

        self.include_upper_var = tk.BooleanVar(value=True)
        self.include_lower_var = tk.BooleanVar(value=True)
        self.include_digits_var = tk.BooleanVar(value=True)
        self.include_symbols_var = tk.BooleanVar(value=True)

        row_vars = [
            ("Include Uppercase (A-Z)", self.include_upper_var),
            ("Include Lowercase (a-z)", self.include_lower_var),
            ("Include Numbers (0-9)", self.include_digits_var),
            ("Include Symbols (!@#$)", self.include_symbols_var),
        ]

        for i, (text, var) in enumerate(row_vars):
            tk.Label(settings_frame, text=text, bg="#fff").grid(
                row=i, column=0, sticky="w", padx=10, pady=5
            )
            chk = tk.Checkbutton(settings_frame, variable=var, command=self.generate_password)
            chk.grid(row=i, column=1, sticky="w", padx=10, pady=5)

        gen_btn = tk.Button(
            main_frame,
            text="🎲 Generate New Password",
            command=self.generate_password,
            bg="#2196F3",
            fg="white",
            font=("Arial", 14, "bold"),
            relief=tk.FLAT,
            activebackground="#1976D2",
            activeforeground="white",
        )
        gen_btn.pack(pady=20)

        tk.Label(
            main_frame,
            text="Powered by Python & secrets module (Cryptographically Secure)",
            fg="#888",
            bg="#f0f0f0",
        ).pack(pady=5)

        self.generate_password()

    def _options(self) -> PasswordOptions:
        return PasswordOptions(
            length=self.length_var.get(),
            include_upper=self.include_upper_var.get(),
            include_lower=self.include_lower_var.get(),
            include_digits=self.include_digits_var.get(),
            include_symbols=self.include_symbols_var.get(),
        )

    def generate_password(self):
        try:
            password = generate_secure_password(self._options())
        except ValueError as e:
            self.preview_label.config(text="")
            messagebox.showerror("Error", str(e))
            return None

        self.preview_label.config(text=password)
        return password

    def update_preview(self, *_args):
        self.length_label.config(
            text=f"Password Length: {self.length_var.get()} characters"
        )
        self.generate_password()

    def copy_password(self):
        current_text = self.preview_label.cget("text")
        if current_text:
            self.root.clipboard_clear()
            self.root.clipboard_append(current_text)
            messagebox.showinfo("Copied!", "Password copied to clipboard.")

    def run(self):
        self.root.mainloop()


if __name__ == "__main__":
    app = PasswordGenerator()
    app.run()
