import locale
from pathlib import Path

path = Path("notes.txt")
path.write_text("Agent notes: caf\u00e9, \U0001F916\n", encoding="utf-8")
print(path.read_bytes())
print(path.read_text(encoding="utf-8"), end="")
print("default encoding:", locale.getpreferredencoding(False))
try:
    print(path.read_text(encoding="cp1252"), end="")
except UnicodeDecodeError as exc:
    print("UnicodeDecodeError:", exc)
