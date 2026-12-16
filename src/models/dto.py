from dataclasses import dataclass


@dataclass(frozen=True)
class WindowsItem:
    hwnd: int
    title_text: str
