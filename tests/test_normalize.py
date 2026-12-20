import pytest

from arabicnorm import normalize, normalize_digits, normalize_letters, strip_diacritics, tokenize

DIACRITICS = "\u0645\u064e\u062f\u064e\u0631\u064e\u0633\u064e\u0629"      # مَدَرَسَة


def test_diacritics_are_removed():
    assert strip_diacritics(DIACRITICS) == "\u0645\u062f\u0631\u0633\u0629"
    assert strip_diacritics("") == ""


def test_alef_forms_fold_together():
    variants = ["\u0623\u062d\u0645\u062f", "\u0625\u062d\u0645\u062f", "\u0622\u062d\u0645\u062f", "\u0627\u062d\u0645\u062f"]
    folded = {normalize_letters(word) for word in variants}
    assert folded == {"\u0627\u062d\u0645\u062f"}


def test_yeh_and_kaf_variants():
    assert normalize_letters("\u0645\u0635\u0637\u0641\u0649") == "\u0645\u0635\u0637\u0641\u064a"
    assert normalize_letters("\u06a9\u062a\u0627\u0628") == "\u0643\u062a\u0627\u0628"


def test_digits_both_ranges():
    assert normalize_digits("\u0661\u0662\u0663") == "123"
    assert normalize_digits("\u06f4\u06f5\u06f6") == "456"
    assert normalize_digits("abc") == "abc"


def test_tatweel_and_whitespace():
    assert normalize("\u0645\u0640\u0640\u062f\u0631\u0633\u0629") == "\u0645\u062f\u0631\u0633\u0629"
    assert normalize("  \u0643\u062a\u0627\u0628   \u062c\u062f\u064a\u062f  ") == "\u0643\u062a\u0627\u0628 \u062c\u062f\u064a\u062f"


def test_steps_can_be_switched_off():
    text = "\u0661\u0662\u0663 \u0623\u062d\u0645\u062f"
    assert normalize(text, digits=False).startswith("\u0661\u0662\u0663")
    assert normalize(text, letters=False).count("\u0623") == 1


def test_idempotent():
    text = "  \u0623\u064e\u062d\u0645\u064e\u062f\u064f  \u0661\u0662\u0663 \u0645\u0640\u062f\u0631\u0633\u0629 "
    once = normalize(text)
    assert normalize(once) == once


def test_non_arabic_text_is_untouched():
    assert normalize("Hello, world 123") == "Hello, world 123"
    assert normalize_letters("Ünïcode") == "Ünïcode"


def test_tokenize_and_validation():
    assert tokenize("\u0643\u062a\u0627\u0628   \u062c\u062f\u064a\u062f") == ["\u0643\u062a\u0627\u0628", "\u062c\u062f\u064a\u062f"]
    assert tokenize("") == []
    with pytest.raises(TypeError):
        normalize(None)
    with pytest.raises(ValueError):
        normalize("x", unicode_form="NFZ")
