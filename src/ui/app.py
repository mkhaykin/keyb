import tkinter as tk
from tkinter import messagebox

from src.domain.service import Service
from src.ui.components.action import ActionPanelFrame
from src.ui.components.input import SecretInputFrame
from src.ui.components.table import WindowsTableFrame
from src.ui.styles import configure_styles


class MainApplication(tk.Tk):
    """Собирает независимые компоненты вместе и связывает их с репозиторием."""

    def __init__(self, repository: Service) -> None:
        super().__init__()
        self._repository = repository

        self.title("Text sender")
        self.geometry("540x340")
        self.minsize(420, 260)
        self.configure(background="#F5F6F8")

        configure_styles(self)

        # Инициализируем крупные блоки-компоненты
        self._input_block = SecretInputFrame(self)
        self._table_block = WindowsTableFrame(
            self,
            on_refresh_click=self._handle_refresh,
        )
        self._actions_block = ActionPanelFrame(
            self,
            on_send_click=self._handle_send,
            on_close_click=self.destroy,
        )

        self._setup_layout()
        self._handle_refresh()

    def _setup_layout(self) -> None:
        self._input_block.grid(row=0, column=0, padx=14, pady=(14, 8), sticky="ew")
        self._table_block.grid(row=1, column=0, padx=14, pady=8, sticky="nsew")
        self._actions_block.grid(row=2, column=0, padx=14, pady=(8, 14), sticky="ew")

        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)

    def _handle_refresh(self) -> None:
        records = self._repository.fetch_records()
        self._table_block.set_records(records)

    def _handle_send(self) -> None:
        selected_hwnd = self._table_block.get_selected_hwnd()
        if not selected_hwnd:
            messagebox.showwarning("Внимание", "Пожалуйста, выберите строку из таблицы!")
            return

        text = self._input_block.get_value()
        self._repository.submit_record(hwnd=selected_hwnd, text=text)
