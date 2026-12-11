import unicodedata

word = "caf\u00e9"
print(len(word), word.encode("utf-8"), len(word.encode("utf-8")))
for ch in "a\u00e9\u20ac\U0001F916":
    print(ch, f"U+{ord(ch):04X}", len(ch.encode("utf-8")), "bytes")

coder = "\U0001F469\u200d\U0001F4BB"
print(coder, len(coder), [f"U+{ord(c):04X}" for c in coder])

composed = "caf\u00e9"
decomposed = "cafe\u0301"
print(composed, decomposed, composed == decomposed)
print(unicodedata.normalize("NFC", decomposed) == composed)

latin = "caf\u00e9".encode("latin-1")
print(latin)
try:
    latin.decode("utf-8")
except UnicodeDecodeError as exc:
    print("UnicodeDecodeError:", exc)
print(latin.decode("utf-8", errors="replace"))
