# arabic-text-normalizer

Arabic text normalisation: remove the harakat and tatweel, fold the alef variants and the yeh and kaf forms, convert Arabic-Indic digits, and unify punctuation. Every step is separate and can be switched off, because some of them throw away information a task may need.

## Layout

```
arabicnorm/normalize.py   normalize, strip_diacritics, normalize_letters, normalize_digits, tokenize
tests/test_normalize.py    9 tests
demo.py                    the run below
```

## Run it

```
pip install -r requirements.txt
python demo.py
python -m pytest -q
```

## Real output

`python demo.py`:

```
two spellings of one sentence, before and after:
  before: مَدْرَسَةٌ جَدِيدَةٌ فِي الإِسْكَنْدَرِيَّة
  after : مدرسة جديدة في الاسكندرية
  before: المدرسة الجديدة في الاسكندرية
  after : المدرسة الجديدة في الاسكندرية

tokens: 22 raw, 22 normalised
distinct: 22 raw, 18 normalised
distinct spellings that normalise to the same token: 8 pairs
  الإِسْكَنْدَرِيَّة  ==  الاسكندرية
  الاسكندرية  ==  الإِسْكَنْدَرِيَّة
  المكتب  ==  المَكْتَبِ
  المَكْتَبِ  ==  المكتب
  علي  ==  عَلَى

alef variants: أحمد إحمد آحمد احمد -> {'احمد'}
digits: العام 2026 | 150 جنيه
```

`python -m pytest -q`:

```
.........                                                                [100%]
9 passed in 0.01s
```

## What the numbers say

- The same sentence written with harakat and without them comes out identical after normalisation.
- On a six-sentence corpus the distinct token count drops from 22 to 18, and 8 pairs of spellings collapse onto the same token (for example `المَكْتَبِ` and `المكتب`, `الإِسْكَنْدَرِيَّة` and `الاسكندرية`).
- All four alef forms (أ إ آ ا) fold to one letter, and `٢٠٢٦` becomes `2026`.
- Normalisation is idempotent: running it twice gives the same string as running it once, which the tests check on a string with diacritics, tatweel, digits and padding.

## Limits

- `ة` is not folded to `ه`. That is a spelling preference in Egyptian writing, not a Unicode variant, so folding it would silently change words. Do it yourself if you want it.
- No stemming and no clitic splitting: `الكتاب` stays one token, so `كتاب` and `الكتاب` are still different tokens.
- Folding the Persian yeh and keheh onto Arabic yeh and kaf loses a real distinction for Persian text. It is on by default because Arabic search usually wants it.
- The punctuation map is short and hand-written. Unusual marks are left alone.
- NFKC runs first by default, which also normalises Latin text and can change presentation forms; pass `unicode_form=""` to skip it.
- Tokenisation splits on spaces only.
