import tkinter as tk
from tkinter import ttk
from typing import Callable

from src.models.dto import WindowsItem


class WindowsTableFrame(ttk.Frame):
    """Компонент таблицы с кнопкой обновления и скроллбаром."""

    def __init__(self, parent: tk.Misc, on_refresh_click: Callable[[], None]) -> None:
        super().__init__(parent)
        self._on_refresh_click = on_refresh_click

        self._tree = ttk.Treeview(
            self,
            columns=("hwnd", "title"),
            show="headings",
            selectmode="browse",
        )
        self._scrollbar = ttk.Scrollbar(
            self,
            orient=tk.VERTICAL,
            command=self._tree.yview,
        )
        self._btn_refresh = ttk.Button(
            self,
            text="Обновить",
            command=self._on_refresh_click,
        )

        self._setup_layout()

    def _setup_layout(self) -> None:
        self._tree.configure(yscrollcommand=self._scrollbar.set)

        self._tree.heading("hwnd", text="hwnd")
        self._tree.column("hwnd", width=60, anchor="center", stretch=False)
        self._tree.heading("title", text="title")
        self._tree.column("title", width=280, anchor="w", stretch=True)

        self._tree.grid(row=0, column=0, sticky="nsew")
        self._scrollbar.grid(row=0, column=1, sticky="ns")
        self._btn_refresh.grid(row=0, column=2, padx=(8, 0), sticky="n")

        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(0, weight=1)

    def set_records(self, items: list[WindowsItem]) -> None:
        self._tree.delete(*self._tree.get_children())
        for item in items:
            self._tree.insert("", tk.END, iid=item.hwnd, values=(item.hwnd, item.title_text))

    def get_selected_hwnd(self) -> int | None:
        selected = self._tree.selection()
        return int(selected[0]) if selected else None
