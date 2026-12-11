import math
import sys
from decimal import Decimal

total = 0.0
for _ in range(10):
    total += 0.1
print(total, total == 1.0, math.isclose(total, 1.0))
print(Decimal(0.1))
print((0.1).hex())
print(sys.float_info.epsilon, sys.float_info.max)
print(2.0 ** 53 + 1 == 2.0 ** 53)
print(round(0.5), round(1.5), round(2.5), round(2.675, 2))
nan = float("nan")
print(nan == nan, math.isnan(nan), float("inf") > sys.float_info.max)
