# minA2E ⌨️

A lightweight Windows tray app that fixes text typed in the wrong keyboard language — instantly converts mistyped Arabic into English and vice versa.

---

## The Problem

You start typing and realize your keyboard was in the wrong language. Instead of deleting everything and retyping, just press **F8** and it's fixed automatically.

---

## How It Works

1. Select the mistyped text
2. Press **F8**
3. The text is instantly converted and replaced

Supports both directions:
- Arabic typed on English layout → converted to correct Arabic
- English typed on Arabic layout → converted to correct English

---

## Installation

### Option 1 — Download the exe (easiest)
Download `minA2E.exe` from the [Releases](../../releases) page and run it. No installation needed.

### Option 2 — Run from source

**Requirements:**
- Python 3.8+
- Windows

**Steps:**
```bash
git clone https://github.com/yourusername/minA2E.git
cd minA2E
pip install -r requirements.txt
python main.py
```

---

## Build exe yourself

```bash
pip install pyinstaller
python -m PyInstaller minA2E.spec
```

The exe will be in the `dist/` folder.

---

## Dependencies

- `keyboard` — global hotkey listener
- `pyperclip` — clipboard access
- `pyautogui` — simulate paste
- `pystray` — system tray icon
- `Pillow` — tray icon image

---

## Project Structure

```
minA2E/
├── main.py          # Entry point
├── tray.py          # System tray + hotkey setup
├── core.py          # Conversion logic
├── minA2E.spec      # PyInstaller build config
└── assets/
    └── icon.png     # Tray icon
```

---

## Usage

Once running, the app lives in your system tray. To exit, right-click the tray icon and select **Exit**.

| Action | Shortcut |
|--------|----------|
| Convert selected text | `F8` |
| Exit app | Right-click tray → Exit |
