"""Normalise a small Arabic corpus and measure how many spellings collapse."""
from arabicnorm import normalize, tokenize

sentences = [
    "\u0645\u064e\u062f\u0652\u0631\u064e\u0633\u064e\u0629\u064c \u062c\u064e\u062f\u0650\u064a\u062f\u064e\u0629\u064c \u0641\u0650\u064a \u0627\u0644\u0625\u0650\u0633\u0652\u0643\u064e\u0646\u0652\u062f\u064e\u0631\u0650\u064a\u064e\u0651\u0629",
    "\u0627\u0644\u0645\u062f\u0631\u0633\u0629 \u0627\u0644\u062c\u062f\u064a\u062f\u0629 \u0641\u064a \u0627\u0644\u0627\u0633\u0643\u0646\u062f\u0631\u064a\u0629",
    "\u0643\u0650\u062a\u064e\u0627\u0628\u064f \u0627\u0644\u0637\u064e\u0651\u0627\u0644\u0650\u0628\u0650 \u0639\u064e\u0644\u064e\u0649 \u0627\u0644\u0645\u064e\u0643\u0652\u062a\u064e\u0628\u0650",
    "\u0627\u0644\u0643\u062a\u0627\u0628 \u0639\u0644\u064a \u0627\u0644\u0645\u0643\u062a\u0628",
    "\u0639\u064e\u0627\u0645 \u0662\u0660\u0662\u0666 \u0645\u0650\u064a\u0644\u0627\u062f\u0650\u064a",
    "\u0633\u0639\u0631 \u0627\u0644\u0645\u0646\u062a\u062c \u0661\u0665\u0660 \u062c\u0646\u064a\u0647\u0627\u064b",
]

print("two spellings of one sentence, before and after:")
for text in sentences[:2]:
    print(f"  before: {text}")
    print(f"  after : {normalize(text)}")
print()

raw_tokens = [token for text in sentences for token in tokenize(text, strip=False)]
clean_tokens = [token for text in sentences for token in tokenize(text)]
print(f"tokens: {len(raw_tokens)} raw, {len(clean_tokens)} normalised")
print(f"distinct: {len(set(raw_tokens))} raw, {len(set(clean_tokens))} normalised")

raw_pairs = {(a, b) for a in raw_tokens for b in raw_tokens if a != b and normalize(a) == normalize(b)}
print(f"distinct spellings that normalise to the same token: {len(raw_pairs)} pairs")
for pair in sorted(raw_pairs)[:5]:
    print(f"  {pair[0]}  ==  {pair[1]}")

print()
variants = ["\u0623\u062d\u0645\u062f", "\u0625\u062d\u0645\u062f", "\u0622\u062d\u0645\u062f", "\u0627\u062d\u0645\u062f"]
print("alef variants:", " ".join(variants), "->", {normalize(word) for word in variants})
print("digits:", normalize("\u0627\u0644\u0639\u0627\u0645 \u0662\u0660\u0662\u0666"),
      "|", normalize("\u0661\u0665\u0660 \u062c\u0646\u064a\u0647"))
