"""sysprobe: report facts about the Python process running this file.

Usage:
    python sysprobe.py [VAR_NAME ...]

Each VAR_NAME is an environment variable that must be set. Values are
never printed, only whether each variable is present.

Exit codes:
    0  all checks passed
    1  at least one check failed (details on stderr)
    2  invalid command-line usage
"""

import os
import platform
import shutil
import sys

MIN_VERSION = (3, 11)
EXIT_OK = 0
EXIT_CHECK_FAILED = 1
EXIT_USAGE = 2


def in_virtualenv() -> bool:
    """True when running inside a virtual environment created by venv."""
    return sys.prefix != sys.base_prefix


def report() -> list[str]:
    """Collect facts about this process as 'label : value' lines."""
    git_path = shutil.which("git") or "NOT FOUND"
    return [
        f"python_version : {platform.python_version()}",
        f"implementation : {platform.python_implementation()}",
        f"executable     : {sys.executable}",
        f"virtualenv     : {'yes' if in_virtualenv() else 'no'}",
        f"os             : {platform.system()} {platform.release()}",
        f"cwd            : {os.getcwd()}",
        f"git            : {git_path}",
    ]


def missing_env_vars(names: list[str]) -> list[str]:
    """Return the names that are not set. Never return their values."""
    return [name for name in names if not os.environ.get(name)]


def main(argv: list[str]) -> int:
    """Run all checks and return the process exit code."""
    if "-h" in argv or "--help" in argv:
        print(__doc__)
        return EXIT_OK
    options = [arg for arg in argv if arg.startswith("-")]
    if options:
        print(f"usage error: unknown option {options[0]}", file=sys.stderr)
        return EXIT_USAGE

    for line in report():
        print(line)

    problems: list[str] = []
    if sys.version_info < MIN_VERSION:
        problems.append("Python 3.11 or newer is required")
    if shutil.which("git") is None:
        problems.append("git was not found on PATH")
    for name in missing_env_vars(argv):
        problems.append(f"environment variable not set: {name}")

    for problem in problems:
        print(f"ERROR: {problem}", file=sys.stderr)
    return EXIT_CHECK_FAILED if problems else EXIT_OK


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
