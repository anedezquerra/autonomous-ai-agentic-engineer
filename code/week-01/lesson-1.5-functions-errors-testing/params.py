def call_tool(name, /, *args, timeout_s=30, **kwargs):
    return f"name={name!r} args={args} timeout_s={timeout_s} kwargs={kwargs}"


def search(query: str, *, limit: int = 5) -> str:
    return f"search({query!r}, limit={limit})"


print(call_tool("search", "pgvector", 3, timeout_s=5, lang="en"))
print(search("agents", limit=2))
for bad in ('search("agents", 2)', 'call_tool(name="search")'):
    try:
        eval(bad)
    except TypeError as exc:
        print(f"{bad:<26} -> TypeError: {exc}")
