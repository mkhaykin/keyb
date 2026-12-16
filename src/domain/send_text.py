import time

import keyboard
import win32con
import win32gui


def send_text_to_hwnd(
    hwnd: int,
    text: str,
    *,
    timeout: float = 0.1,
    delay: float = 0.05,
) -> None:

    placement = win32gui.GetWindowPlacement(hwnd)
    if placement[1] == win32con.SW_SHOWMINIMIZED:
        (win32gui.ShowWindow(hwnd, win32con.SW_RESTORE))
        time.sleep(timeout)

    win32gui.SetForegroundWindow(hwnd)

    keyboard.write(text, delay=delay)
