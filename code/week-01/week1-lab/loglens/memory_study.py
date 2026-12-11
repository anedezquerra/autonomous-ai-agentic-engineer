"""memory_study.py: peak memory of reading a log all at once vs streaming."""

import tracemalloc


def count_all_at_once(path: str) -> int:
    with open(path, encoding="utf-8") as handle:
        lines = handle.readlines()            # every line in memory at once
    return sum(1 for line in lines if " ERROR " in line)


def count_streaming(path: str) -> int:
    with open(path, encoding="utf-8") as handle:
        return sum(1 for line in handle if " ERROR " in line)


for func in (count_all_at_once, count_streaming):
    tracemalloc.start()
    errors = func("app.log")
    _, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    print(f"{func.__name__:<18} errors={errors}  peak={peak / 1024:,.0f} KiB")
