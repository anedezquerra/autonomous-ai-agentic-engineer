from collections.abc import Callable

TOOLS: dict[str, Callable[..., str]] = {}


def tool(func: Callable[..., str]) -> Callable[..., str]:
    """Decorator: register func in TOOLS under its own name."""
    TOOLS[func.__name__] = func
    return func


@tool
def echo(text: str) -> str:
    """Return the text unchanged."""
    return text


@tool
def shout(text: str) -> str:
    """Return the text in capitals."""
    return text.upper() + "!"


print(sorted(TOOLS))
for name in ("echo", "shout"):
    func = TOOLS[name]
    print(f"{name}: {func('ready')}   doc={func.__doc__!r}")
print(type(echo).__name__, echo.__name__, callable(echo))
