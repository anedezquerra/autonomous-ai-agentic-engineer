import ast
import dis


def add_tax(price, rate):
    return price * (1 + rate)


print(ast.dump(ast.parse("total = price * 2"), indent=2))
dis.dis(add_tax)
