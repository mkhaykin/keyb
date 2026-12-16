import os
from typing import Any

import win32gui
import win32process

from src.models.dto import WindowsItem


def get_all_open_windows(
    *,
    skip_own_window: bool = True,
) -> list[WindowsItem]:
    windows_list = []
    own_pid = os.getpid()

    def callback(hwnd: int, _: Any) -> None:
        if win32gui.IsWindowVisible(hwnd):
            title = win32gui.GetWindowText(hwnd)
            _, pid = win32process.GetWindowThreadProcessId(hwnd)

            if title:
                if not skip_own_window or own_pid != pid:
                    windows_list.append(WindowsItem(hwnd=hwnd, title_text=title))

    win32gui.EnumWindows(callback, windows_list)
    return windows_list


if __name__ == "__main__":
    open_windows = get_all_open_windows()

    print(f"{'HWND':<10} | {'Название окна'}")
    print("-" * 50)
    for item in open_windows:
        print(f"{item.hwnd:<10} | {item.title_text}")
