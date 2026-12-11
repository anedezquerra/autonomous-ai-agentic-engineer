"""run_demos.py: run every Week 1 concept demo and report how each one ended.

Usage:
    python run_demos.py            run all demos except the slow timing study
    python run_demos.py --all      also run timing_study.py (about two minutes)
    python run_demos.py --show     also print each demo's output

Demos run in a temporary folder, so the files they write (notes.txt,
app.log) do not clutter this folder. A demo passes when its exit code is
the one the book shows: some demos end with an error on purpose.
"""

import os
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent

# (lesson folder, script, arguments, expected exit code, standard input)
DEMOS = [
    ("lesson-1.1-terminal-and-python", "internals.py", [], 0, ""),
    ("lesson-1.1-terminal-and-python", "cli_template.py", [], 0, ""),
    ("lesson-1.1-terminal-and-python", "sysprobe.py", [], None, ""),
    ("lesson-1.1-terminal-and-python", "upper.py", [], 0, "hello\nagents\n"),
    ("lesson-1.2-git", "git_blob_hash.py", [], 0, ""),
    ("lesson-1.3-data-model", "objects.py", [], 0, ""),
    ("lesson-1.3-data-model", "aliasing.py", [], 0, ""),
    ("lesson-1.3-data-model", "identity.py", [], 0, ""),
    ("lesson-1.3-data-model", "copies.py", [], 0, ""),
    ("lesson-1.3-data-model", "hashing.py", [], 0, ""),
    ("lesson-1.3-data-model", "integers.py", [], 0, ""),
    ("lesson-1.3-data-model", "floats.py", [], 0, ""),
    ("lesson-1.3-data-model", "ledger.py", [], 0, ""),
    ("lesson-1.3-data-model", "text.py", [], 0, ""),
    ("lesson-1.3-data-model", "typing_demo.py", [], 0, ""),
    ("lesson-1.3-data-model", "sharing.py", [], 0, ""),
    ("lesson-1.3-data-model", "money.py", [], 0, ""),
    ("lesson-1.3-data-model", "files.py", [], 0, ""),
    ("lesson-1.4-control-flow-and-collections", "routing.py", [], 0, ""),
    ("lesson-1.4-control-flow-and-collections", "iteration.py", [], 0, ""),
    ("lesson-1.4-control-flow-and-collections", "builtins_demo.py", [], 0, ""),
    ("lesson-1.4-control-flow-and-collections", "list_growth.py", [], 0, ""),
    ("lesson-1.4-control-flow-and-collections", "dict_order.py", [], 0, ""),
    ("lesson-1.4-control-flow-and-collections", "gen_logs.py", [], 0, ""),
    ("lesson-1.4-control-flow-and-collections", "memory_study.py", [], 0, ""),
    ("lesson-1.4-control-flow-and-collections", "loglens.py", ["app.log"], 0, ""),
    ("lesson-1.5-functions-errors-testing", "params.py", [], 0, ""),
    ("lesson-1.5-functions-errors-testing", "defaults.py", [], 0, ""),
    ("lesson-1.5-functions-errors-testing", "hints.py", [], 1, ""),
    ("lesson-1.5-functions-errors-testing", "scope.py", [], 0, ""),
    ("lesson-1.5-functions-errors-testing", "registry.py", [], 0, ""),
    ("lesson-1.5-functions-errors-testing", "flow.py", [], 0, ""),
    ("lesson-1.5-functions-errors-testing", "chaining.py", [], 1, ""),
    ("lesson-1.6-agent-loop", "records.py", [], 0, ""),
]
SLOW = [("lesson-1.4-control-flow-and-collections", "timing_study.py", [], 0, "")]


def main(argv: list[str]) -> int:
    demos = DEMOS + (SLOW if "--all" in argv else [])
    show = "--show" in argv
    failures = 0
    with tempfile.TemporaryDirectory() as workdir:
        for folder, script, args, expected, stdin in demos:
            path = HERE / folder / script
            done = subprocess.run(
                [sys.executable, str(path), *args],
                cwd=workdir, input=stdin, capture_output=True,
                text=True, encoding="utf-8", errors="replace",
                # Pipes, unlike a terminal, use the locale encoding on Windows;
                # UTF-8 lets the emoji demos print.
                env={**os.environ, "PYTHONIOENCODING": "utf-8"},
            )
            # None: the exit code depends on the machine (sysprobe checks for git).
            ok = expected is None or done.returncode == expected
            failures += not ok
            status = "ok  " if ok else "FAIL"
            note = "" if done.returncode == 0 else f"  (exit {done.returncode}, expected)"
            if not ok:
                note = f"  (exit {done.returncode}, expected {expected})"
            print(f"{status} {folder}/{script}{note}")
            if show or not ok:
                print(done.stdout + done.stderr)
    print(f"\n{len(demos) - failures} of {len(demos)} demos behaved as the book shows")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
