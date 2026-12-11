"""timing_study.py: measure how running time grows with input size."""

import random
import time
from collections import deque


def unique_with_list(items: list[str]) -> list[str]:
    seen: list[str] = []
    for item in items:
        if item not in seen:          # scans the whole list: O(len(seen))
            seen.append(item)
    return seen


def unique_with_set(items: list[str]) -> list[str]:
    seen: set[str] = set()
    result: list[str] = []
    for item in items:
        if item not in seen:          # one hash lookup: O(1) on average
            seen.add(item)
            result.append(item)
    return result


def drain_list(n: int) -> None:
    queue = list(range(n))
    while queue:
        queue.pop(0)                  # shifts every remaining element


def drain_deque(n: int) -> None:
    queue = deque(range(n))
    while queue:
        queue.popleft()               # O(1) at either end


def best_of(func, arg, repeats: int = 3) -> float:
    """Return the fastest of several runs, in milliseconds."""
    timings = []
    for _ in range(repeats):
        start = time.perf_counter()
        func(arg)
        timings.append(time.perf_counter() - start)
    return min(timings) * 1000


def main() -> None:
    rng = random.Random(7)
    print(f"{'n':>7} {'list ms':>9} {'set ms':>8} {'pop(0) ms':>10} {'deque ms':>9}")
    for n in (2_000, 4_000, 8_000, 16_000, 32_000):
        ids = [f"id{i}" for i in range(n)]
        rng.shuffle(ids)
        assert unique_with_list(ids) == unique_with_set(ids)
        print(f"{n:>7} {best_of(unique_with_list, ids):>9.1f} "
              f"{best_of(unique_with_set, ids):>8.2f} "
              f"{best_of(drain_list, n * 10):>10.1f} "
              f"{best_of(drain_deque, n * 10):>9.2f}")


if __name__ == "__main__":
    main()
