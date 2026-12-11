# The last line raises on purpose: the lesson shows the full traceback
# that an uncaught, chained exception prints.

class ToolError(Exception):
    """Base class for every error a tool reports to the agent loop."""


class ToolArgumentError(ToolError):
    """The arguments were invalid; retrying with the same ones will fail."""


def divide(a: float, b: float) -> float:
    try:
        return a / b
    except ZeroDivisionError as exc:
        raise ToolArgumentError(f"cannot divide {a} by zero") from exc


try:
    divide(1, 0)
except ToolError as exc:
    print(type(exc).__name__, "|", exc, "| cause:", repr(exc.__cause__))
    exc.add_note("tool=calculator step=3")
    print("notes:", exc.__notes__)

divide(1, 0)
