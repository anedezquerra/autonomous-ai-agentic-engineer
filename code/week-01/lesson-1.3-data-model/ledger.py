from decimal import Decimal

calls = 1_000_000
float_total = 0.0
decimal_total = Decimal("0")
for _ in range(calls):
    float_total += 0.0001             # example cost of one call, in USD
    decimal_total += Decimal("0.0001")

print(float_total)
print(decimal_total)
print(float_total == 100.0, decimal_total == Decimal("100"))
