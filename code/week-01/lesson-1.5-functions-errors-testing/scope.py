calls = 0


def count_call():
    calls += 1        # assignment makes `calls` local to this function


try:
    count_call()
except UnboundLocalError as exc:
    print("UnboundLocalError:", exc)


def make_counter():
    count = 0

    def increment() -> int:
        nonlocal count
        count += 1
        return count

    return increment


tick = make_counter()
print(tick(), tick(), tick())
other = make_counter()
print(other(), tick())
