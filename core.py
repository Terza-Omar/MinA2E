import keyboard
import pyperclip
import pyautogui
import time


def english_to_arabic(text):
    data = {
        # Letters
        "a": "ش",
        "b": "لا",
        "c": "ؤ",
        "d": "ي",
        "e": "ث",
        "f": "ب",
        "g": "ل",
        "h": "ا",
        "i": "ه",
        "j": "ت",
        "k": "ن",
        "l": "م",
        "m": "ة",
        "n": "ى",
        "o": "خ",
        "p": "ح",
        "q": "ض",
        "r": "ق",
        "s": "س",
        "t": "ف",
        "u": "ع",
        "v": "ر",
        "w": "ص",
        "x": "ء",
        "y": "غ",
        "z": "ظ",

        # Numbers row (normal)
        "`": "ذ",
        "1": "١",
        "2": "٢",
        "3": "٣",
        "4": "٤",
        "5": "٥",
        "6": "٦",
        "7": "٧",
        "8": "٨",
        "9": "٩",
        "0": "٠",
        "-": "-",
        "=": "=",

        # Shift + numbers row
        "~": "ّ",  # shadda
        "!": "!",
        "@": "@",
        "#": "#",
        "$": "$",
        "%": "٪",
        "^": "^",
        "&": "&",
        "*": "*",
        "(": ")",
        ")": "(",
        "_": "-",
        "+": "+",

        # Brackets and punctuation
        "[": "ج",
        "]": "د",
        "\\": "\\",
        "{": "ﺝ",
        "}": "ﺩ",
        "|": "|",

        ";": "ك",
        "'": "ط",
        ":": "ﻙ",
        "\"": "ﻁ",

        ",": "و",
        ".": "ز",
        "/": "ظ",
        "<": "،",  # Arabic comma
        ">": ".",
        "?": "؟",  # Arabic question mark

        # Space
        " ": " ",
    }
    result = []
    for letter in text:
        temp = data.get(letter, letter)
        result.append(temp)
    return "".join(result)


def arabic_to_english(text):
    data = {
        # Letters
        "ش": "a",
        "لا": "b",
        "ؤ": "c",
        "ي": "d",
        "ث": "e",
        "ب": "f",
        "ل": "g",
        "ا": "h",
        "ه": "i",
        "ت": "j",
        "ن": "k",
        "م": "l",
        "ة": "m",
        "ى": "n",
        "خ": "o",
        "ح": "p",
        "ض": "q",
        "ق": "r",
        "س": "s",
        "ف": "t",
        "ع": "u",
        "ر": "v",
        "ص": "w",
        "ء": "x",
        "غ": "y",
        "ظ": "z",

        # Numbers
        "ذ": "`",
        "١": "1",
        "٢": "2",
        "٣": "3",
        "٤": "4",
        "٥": "5",
        "٦": "6",
        "٧": "7",
        "٨": "8",
        "٩": "9",
        "٠": "0",

        # Shift + numbers
        "ّ": "~",  # shadda
        "٪": "%",
        ")": "(",
        "(": ")",

        # Brackets and punctuation
        "ج": "[",
        "د": "]",
        "ﺝ": "{",
        "ﺩ": "}",
        "ك": ";",
        "ط": "'",
        "ﻙ": ":",
        "ﻁ": "\"",
        "و": ",",
        "ز": ".",
        "،": "<",  # Arabic comma
        "؟": "?",  # Arabic question mark

        # Space
        " ": " ",
    }
    text = text.replace("لا", "b")
    return "".join(data.get(char, char) for char in text)


def key_mapping(text):
    if "\u0600" <= text[0] <= "\u06FF":
        return arabic_to_english(text)
    else:
        return english_to_arabic(text)


def grabtext():
    pyautogui.hotkey("ctrl", "c")
    time.sleep(0.1)
    grabbedtext = pyperclip.paste()
    fixed = key_mapping(grabbedtext)
    pyperclip.copy(fixed)
    time.sleep(0.05)

    pyautogui.hotkey("ctrl", "v")


# test area + main
#print(key_mapping(input("paste the text you have mistaken with: ")))
#print("ready to go")


