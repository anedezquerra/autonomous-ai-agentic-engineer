"""gen_logs.py: write a reproducible synthetic agent log for Lesson 1.4.

Usage:
    python gen_logs.py [LINES]      (default 200000; writes app.log)
"""

import random
import sys
from datetime import datetime, timedelta, timezone

LEVELS = ["DEBUG", "INFO", "INFO", "INFO", "WARNING", "ERROR"]
COMPONENTS = ["planner", "retriever", "tool:search", "tool:email", "llm"]
ERRORS = [
    "timeout after 30s",
    "rate limit exceeded",
    "invalid tool arguments",
    "connection reset",
    "schema validation failed",
]


def main(argv: list[str]) -> int:
    lines = int(argv[0]) if argv else 200_000
    rng = random.Random(42)          # fixed seed: same file on every machine
    start = datetime(2026, 1, 7, 9, 0, tzinfo=timezone.utc)
    with open("app.log", "w", encoding="utf-8", newline="\n") as out:
        for i in range(lines):
            if rng.random() < 0.001:
                out.write("#### corrupted line\n")
                continue
            ts = (start + timedelta(seconds=i)).strftime("%Y-%m-%dT%H:%M:%SZ")
            level = rng.choice(LEVELS)
            component = rng.choice(COMPONENTS)
            user = f"u{rng.randrange(5000):04d}"
            latency = int(rng.lognormvariate(5, 0.6))
            msg = rng.choice(ERRORS) if level == "ERROR" else "ok"
            out.write(f"{ts} {level} {component} user={user} "
                      f"latency_ms={latency} msg={msg}\n")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
