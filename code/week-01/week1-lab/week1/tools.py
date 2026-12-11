"""week1.tools: small deterministic tools for Saturday's agent loop.

Every tool validates its arguments and reports bad ones by raising
ToolArgumentError, so the caller can tell "the model asked for something
impossible" from a bug in the tool itself.
"""

import operator

UNITS = {"h": 3600, "m": 60, "s": 1}
OPERATIONS = {
    "add": operator.add,
    "sub": operator.sub,
    "mul": operator.mul,
    "div": operator.truediv,
}


class ToolError(Exception):
    """Base class for every error a tool reports to the agent loop."""


class ToolArgumentError(ToolError):
    """The arguments were invalid; retrying with the same ones will fail."""


def calculate(op: str, a: float, b: float) -> float:
    """Apply a binary arithmetic operation: add, sub, mul or div."""
    try:
        func = OPERATIONS[op]
    except KeyError:
        raise ToolArgumentError(
            f"unknown operation {op!r}; expected one of {sorted(OPERATIONS)}"
        ) from None
    try:
        return func(a, b)
    except ZeroDivisionError as exc:
        raise ToolArgumentError("division by zero") from exc


def parse_duration(text: str) -> int:
    """Convert a duration such as '90s', '2m' or '1h30m' to seconds.

    Units must appear at most once each, in the order h, m, s.
    """
    total = 0
    digits = ""
    last_unit = -1                       # position in "hms" of the last unit
    for char in text.strip().lower():
        if "0" <= char <= "9":
            digits += char
        elif char in UNITS:
            position = "hms".index(char)
            if not digits or position <= last_unit:
                raise ToolArgumentError(f"invalid duration {text!r}")
            total += int(digits) * UNITS[char]
            digits = ""
            last_unit = position
        else:
            raise ToolArgumentError(f"invalid duration {text!r}")
    if digits or last_unit == -1:        # trailing number, or no unit at all
        raise ToolArgumentError(f"invalid duration {text!r}")
    return total


def word_count(text: str) -> int:
    """Count whitespace-separated words."""
    return len(text.split())
