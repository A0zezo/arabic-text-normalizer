"""Arabic text normalisation: the differences that make two spellings of one word look different.

Arabic text arrives with optional diacritics, with the same letter written several ways (alef with
hamza, alef with madda, alef wasla), with tatweel stretched through words for justification, and with
Arabic-Indic digits. Search and matching usually wants all of those folded away. Each step here is
separate and switchable, because some of them lose information that a task may need.
"""
from __future__ import annotations

import re
import unicodedata

# harakat and Quranic marks, plus the superscript alef
_DIACRITICS = set("\u064b\u064c\u064d\u064e\u064f\u0650\u0651\u0652\u0653\u0654\u0655\u0670"
                  "\u06d6\u06d7\u06d8\u06d9\u06da\u06db\u06dc\u06df\u06e0\u06e1\u06e2\u06e3"
                  "\u06e4\u06e7\u06e8\u06ea\u06eb\u06ec\u06ed")
_TATWEEL = "\u0640"

_LETTER_FOLDS = {
    "\u0623": "\u0627",   # alef with hamza above
    "\u0625": "\u0627",   # alef with hamza below
    "\u0622": "\u0627",   # alef with madda
    "\u0671": "\u0627",   # alef wasla
    "\u0672": "\u0627",
    "\u0673": "\u0627",
    "\u0649": "\u064a",   # alef maksura to yeh
    "\u06cc": "\u064a",   # farsi yeh to yeh
    "\u06a9": "\u0643",   # keheh to kaf
}

_DIGITS = {code: str(index) for index, code in enumerate(range(0x0660, 0x066A))}
_DIGITS.update({code: str(index) for index, code in enumerate(range(0x06F0, 0x06FA))})

_PUNCTUATION = {"\u060c": ",", "\u061b": ";", "\u061f": "?", "\u066a": "%", "\u066b": ".",
                "\u066c": ",", "\u2010": "-", "\u2011": "-", "\u2013": "-", "\u2014": "-",
                "\u00ab": '"', "\u00bb": '"', "\u201c": '"', "\u201d": '"', "\u2018": "'",
                "\u2019": "'"}

_WHITESPACE = re.compile(r"\s+")


def strip_diacritics(text: str) -> str:
    return "".join(char for char in text if char not in _DIACRITICS and char != _TATWEEL)


def normalize_letters(text: str) -> str:
    return "".join(_LETTER_FOLDS.get(char, char) for char in text)


def normalize_digits(text: str) -> str:
    return "".join(_DIGITS.get(ord(char), char) for char in text)


def normalize_punctuation(text: str) -> str:
    return "".join(_PUNCTUATION.get(char, char) for char in text)


def normalize(text: str, *, diacritics: bool = True, letters: bool = True, digits: bool = True,
              punctuation: bool = True, tatweel: bool = True, whitespace: bool = True,
              unicode_form: str = "NFKC") -> str:
    """Fold the requested differences away. Every step is idempotent, and so is the whole function."""
    if not isinstance(text, str):
        raise TypeError("text must be a string")
    if unicode_form not in ("NFC", "NFD", "NFKC", "NFKD", ""):
        raise ValueError(f"unknown unicode form {unicode_form!r}")
    result = text
    if unicode_form:
        result = unicodedata.normalize(unicode_form, result)
    if diacritics or tatweel:
        result = "".join(char for char in result
                         if not ((diacritics and char in _DIACRITICS) or (tatweel and char == _TATWEEL)))
    if letters:
        result = normalize_letters(result)
    if digits:
        result = normalize_digits(result)
    if punctuation:
        result = normalize_punctuation(result)
    if whitespace:
        result = _WHITESPACE.sub(" ", result).strip()
    return result


def tokenize(text: str, *, strip: bool = True) -> list[str]:
    """Split on whitespace after optional normalisation; punctuation stays attached to its word."""
    prepared = normalize(text) if strip else text
    return [word for word in prepared.split(" ") if word]
