print(2 ** 100)
print(-7 // 2, -7 % 2, divmod(-7, 2))
print(7 / 2, type(7 / 2))
try:
    int("9" * 5000)
except ValueError as exc:
    print("ValueError:", exc)
