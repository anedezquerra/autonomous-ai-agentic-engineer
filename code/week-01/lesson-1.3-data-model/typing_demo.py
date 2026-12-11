value = "3"
print(type(value))
value = 3
print(type(value))
try:
    print("3" + 4)
except TypeError as exc:
    print("TypeError:", exc)
print(int("3") + 4, "3" + str(4))
for v in [0, 0.0, "", [], {}, None, "0", [0], -1]:
    print(repr(v), bool(v))
