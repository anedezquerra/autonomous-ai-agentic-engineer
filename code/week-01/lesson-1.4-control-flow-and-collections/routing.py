def route(action: dict) -> str:
    match action:
        case {"tool": "search", "query": str(query)} if query.strip():
            return f"searching for {query!r}"
        case {"tool": "email", "to": str(to), "body": str()}:
            return f"drafting email to {to}"
        case {"tool": str(name)}:
            return f"error: unknown tool or bad arguments for {name!r}"
        case _:
            return "error: not a tool call"


print(route({"tool": "search", "query": "pgvector indexes"}))
print(route({"tool": "search", "query": "   "}))
print(route({"tool": "email", "to": "ada@example.com", "body": "Hi"}))
print(route({"tool": "delete_everything"}))
print(route({"answer": 42}))
