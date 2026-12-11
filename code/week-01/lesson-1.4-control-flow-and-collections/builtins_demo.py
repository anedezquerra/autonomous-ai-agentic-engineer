tools = ["search", "email", "calendar"]
latency = [120, 340, 95]

for i, name in enumerate(tools, start=1):
    print(i, name)
print(dict(zip(tools, latency)))
print(sorted(zip(tools, latency), key=lambda pair: pair[1]))
print({name: ms for name, ms in zip(tools, latency) if ms < 200})
print(any(ms > 300 for ms in latency), all(ms > 50 for ms in latency))
try:
    list(zip(tools, [1, 2], strict=True))
except ValueError as exc:
    print("ValueError:", exc)
