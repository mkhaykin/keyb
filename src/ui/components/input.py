import tkinter as tk
from tkinter import ttk


class SecretInputFrame(ttk.Frame):
    """Компонент поля ввода с кнопкой переключения видимости."""

    def __init__(self, parent: tk.Misc) -> None:
        super().__init__(parent)
        self._is_hidden = True

        self._entry = ttk.Entry(self, show="*")
        self._btn_eye = ttk.Button(
            self,
            text="👁",
            width=3,
            command=self._toggle_visibility,
        )

        self._setup_layout()

    def _setup_layout(self) -> None:
        self._entry.grid(row=0, column=0, padx=(0, 6), sticky="ew")
        self._btn_eye.grid(row=0, column=1, sticky="e")
        self.grid_columnconfigure(0, weight=1)

    def _toggle_visibility(self) -> None:
        self._is_hidden = not self._is_hidden
        self._entry.config(show="*" if self._is_hidden else "")
        self._btn_eye.config(text="👁" if self._is_hidden else "🙈")

    def get_value(self) -> str:
        """Публичный контракт компонента для получения введённого текста."""
        return self._entry.get()
