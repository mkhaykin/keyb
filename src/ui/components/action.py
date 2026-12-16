import tkinter as tk
from tkinter import ttk
from typing import Callable


class ActionPanelFrame(ttk.Frame):
    """Нижняя панель с кнопками подтверждения и закрытия."""

    def __init__(
        self,
        parent: tk.Misc,
        on_send_click: Callable[[], None],
        on_close_click: Callable[[], None],
    ) -> None:
        super().__init__(parent)
        self._btn_send = ttk.Button(
            self,
            text="Отправить",
            style="Primary.TButton",
            command=on_send_click,
        )
        self._btn_close = ttk.Button(
            self,
            text="Закрыть",
            command=on_close_click,
        )

        self._setup_layout()

    def _setup_layout(self) -> None:
        self._btn_send.grid(row=0, column=0, padx=(0, 8), sticky="ew")
        self._btn_close.grid(row=0, column=1, sticky="ew")
        self.grid_columnconfigure(0, weight=1)
