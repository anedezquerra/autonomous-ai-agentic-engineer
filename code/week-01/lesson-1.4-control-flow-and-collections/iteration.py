steps = ["plan", "act", "observe"]
it = iter(steps)
print(next(it), next(it), next(it))
try:
    next(it)
except StopIteration:
    print("StopIteration: the iterator is exhausted")


def countdown(n: int):
    print("  (generator started)")
    while n > 0:
        yield n
        n -= 1


gen = countdown(3)
print("created", type(gen).__name__)
print(list(gen))
print(list(gen))

squares = (x * x for x in range(10**12))
print(next(squares), next(squares), next(squares))
