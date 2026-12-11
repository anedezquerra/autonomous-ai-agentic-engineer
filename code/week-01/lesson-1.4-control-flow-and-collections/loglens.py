"""loglens: summarise an agent application log.

Usage:
    python loglens.py LOGFILE [--top N] [--window N]

Exit codes:
    0  summary printed
    1  the log file could not be read
    2  invalid command-line usage (reported by argparse)
"""

import argparse
import math
import sys
from collections import Counter, defaultdict, deque
from collections.abc import Iterable, Iterator

EXIT_OK = 0
EXIT_READ_ERROR = 1
LEVELS = ("DEBUG", "INFO", "WARNING", "ERROR")


def parse_line(line: str) -> dict | None:
    """Turn one log line into a record, or None if it is malformed."""
    parts = line.rstrip("\n").split(" ", 5)
    if len(parts) != 6 or parts[1] not in LEVELS:
        return None
    ts, level, component, user, latency, msg = parts
    if not (user.startswith("user=") and latency.startswith("latency_ms=")
            and msg.startswith("msg=")):
        return None
    try:
        latency_ms = int(latency.removeprefix("latency_ms="))
    except ValueError:
        return None
    return {
        "ts": ts,
        "level": level,
        "component": component,
        "user": user.removeprefix("user="),
        "latency_ms": latency_ms,
        "msg": msg.removeprefix("msg="),
    }


def records(lines: Iterable[str], counts: Counter) -> Iterator[dict]:
    """Yield parsed records lazily; count malformed lines in counts."""
    for line in lines:
        record = parse_line(line)
        if record is None:
            counts["malformed"] += 1
            continue
        yield record


def percentile(values: list[int], p: float) -> int:
    """Nearest-rank percentile: the smallest value >= p% of the data."""
    ordered = sorted(values)
    rank = math.ceil(p / 100 * len(ordered))
    return ordered[max(rank, 1) - 1]


def summarise(stream: Iterable[dict], window: int) -> dict:
    levels: Counter = Counter()
    errors: Counter = Counter()
    latencies: defaultdict[str, list[int]] = defaultdict(list)
    users: set[str] = set()
    recent_errors: deque = deque(maxlen=window)

    for record in stream:
        levels[record["level"]] += 1
        latencies[record["component"]].append(record["latency_ms"])
        users.add(record["user"])
        match record:
            case {"level": "ERROR", "msg": msg}:
                errors[msg] += 1
                recent_errors.append(record)
            case _:
                pass

    return {
        "levels": levels,
        "errors": errors,
        "latencies": latencies,
        "users": users,
        "recent_errors": recent_errors,
    }


def report(summary: dict, counts: Counter, top: int) -> list[str]:
    total = sum(summary["levels"].values())
    lines = [f"records        : {total}",
             f"malformed      : {counts['malformed']}",
             f"distinct users : {len(summary['users'])}",
             "levels         : " + ", ".join(
                 f"{lvl}={summary['levels'][lvl]}" for lvl in LEVELS)]
    lines.append(f"top {top} errors:")
    for msg, n in summary["errors"].most_common(top):
        lines.append(f"  {n:>6}  {msg}")
    lines.append("p95 latency by component (ms):")
    for component in sorted(summary["latencies"]):
        values = summary["latencies"][component]
        lines.append(f"  {component:<12} {percentile(values, 95):>5}")
    lines.append(f"last {len(summary['recent_errors'])} errors:")
    for record in summary["recent_errors"]:
        lines.append(f"  {record['ts']} {record['component']}: {record['msg']}")
    return lines


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(prog="loglens",
                                     description="Summarise an agent log.")
    parser.add_argument("logfile")
    parser.add_argument("--top", type=int, default=5)
    parser.add_argument("--window", type=int, default=3)
    args = parser.parse_args(argv)

    counts: Counter = Counter()
    try:
        with open(args.logfile, encoding="utf-8") as handle:
            summary = summarise(records(handle, counts), args.window)
    except OSError as exc:
        print(f"error: cannot read {args.logfile}: {exc.strerror}",
              file=sys.stderr)
        return EXIT_READ_ERROR

    for line in report(summary, counts, args.top):
        print(line)
    return EXIT_OK


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
