import sys
import time


def open_App(name):
    """Opens a program the way you do it: Windows key, its name, Enter."""
    import pyautogui as gui
    if sys.platform == "darwin":
        gui.hotkey("command", "space")
    else:
        gui.press("win")
    time.sleep(0.6)
    gui.write(name, interval=0.03)
    time.sleep(0.8)
    gui.press("enter")
