import pystray
from pystray import MenuItem as item
from PIL import Image
import threading
import keyboard
import os
import sys

from core import grabtext


def resource_path(relative_path):
    if hasattr(sys, '_MEIPASS'):
        return os.path.join(sys._MEIPASS, relative_path)
    return os.path.join(os.path.abspath("."), relative_path)


def start_hotkey():
    keyboard.add_hotkey('f8', grabtext)
    keyboard.wait()  # Keep thread alive so hotkey stays registered


def on_exit(icon, menu_item):
    icon.stop()
    keyboard.unhook_all()


def setup_tray():
    image = Image.open(resource_path("assets/icon.png"))

    menu = (item('Exit', on_exit),)

    icon = pystray.Icon("minA2E", image, "minA2E", menu)

    threading.Thread(target=start_hotkey, daemon=True).start()

    icon.run()


if __name__ == "__main__":
    setup_tray()