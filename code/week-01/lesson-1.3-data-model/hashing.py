visited = {("example.org", 443), ("example.org", 80)}
print(("example.org", 443) in visited)
print(hash("abc") == hash("abc"))

try:
    cache = {["search", "ada"]: "result"}
except TypeError as exc:
    print("TypeError:", exc)

try:
    key = ("search", ["ada"])
    print(hash(key))
except TypeError as exc:
    print("TypeError:", exc)
