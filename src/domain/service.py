from src.domain.send_text import send_text_to_hwnd
from src.domain.windows import get_all_open_windows
from src.models.dto import WindowsItem


class Service:
    @staticmethod
    def fetch_records() -> list[WindowsItem]:
        return get_all_open_windows()

    @staticmethod
    def submit_record(hwnd: int, text: str) -> None:
        send_text_to_hwnd(hwnd, text)
