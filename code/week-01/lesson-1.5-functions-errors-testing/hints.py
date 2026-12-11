# Raises AttributeError on purpose. Run "python -m mypy hints.py" to see
# the type checker report the same bug without running the code.

def find_email(directory: dict[str, str], name: str) -> str | None:
    """Return the address for name, or None if there is no entry."""
    return directory.get(name)


address = find_email({"ada": "ada@example.com"}, "alan")
print(address.upper())
