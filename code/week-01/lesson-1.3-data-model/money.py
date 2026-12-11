from decimal import ROUND_HALF_UP, Decimal
from fractions import Fraction

# Example prices only: USD per one million tokens.
price_in = Decimal("3.00")
price_out = Decimal("15.00")
tokens_in, tokens_out = 12_345, 678

cost = (tokens_in * price_in + tokens_out * price_out) / Decimal(1_000_000)
print(cost)
print(cost.quantize(Decimal("0.0001"), rounding=ROUND_HALF_UP))

float_cost = (tokens_in * 3.00 + tokens_out * 15.00) / 1_000_000
print(float_cost)

print(Decimal(0.1) == Decimal("0.1"))
print(Fraction(1, 3) + Fraction(1, 6))
