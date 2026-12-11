"""toolname: one-line description.

Usage, inputs, outputs and exit codes are documented here.
"""

import sys

EXIT_OK = 0


def main(argv: list[str]) -> int:
    """Do the work and return the process exit code."""
    print("result goes to stdout")
    return EXIT_OK


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
