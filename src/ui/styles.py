import tkinter as tk
from tkinter import ttk


def configure_styles(root: tk.Tk) -> None:
    style = ttk.Style(root)
    # Используем современную кроссплатформенную тему вместо системной классики
    if "clam" in style.theme_names():
        style.theme_use("clam")

    style.configure("TFrame", background="#F5F6F8")
    style.configure("TEntry", padding=5, font=("Segoe UI", 10))
    style.configure("TButton", padding=(10, 5), font=("Segoe UI", 9))

    # Акцентный стиль для главной кнопки действия
    style.configure(
        "Primary.TButton",
        background="#2E7D32",
        foreground="white",
        font=("Segoe UI", 9, "bold"),
    )
    style.map(
        "Primary.TButton",
        background=[("active", "#1B5E20"), ("disabled", "#A5D6A7")],
    )

    style.configure("Treeview", rowheight=26, font=("Segoe UI", 10))
    style.configure("Treeview.Heading", font=("Segoe UI", 9, "bold"))
