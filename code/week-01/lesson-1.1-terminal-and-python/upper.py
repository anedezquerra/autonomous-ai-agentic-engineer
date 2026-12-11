"""upper.py: copy standard input to standard output in upper case."""

import sys

count = 0
for line in sys.stdin:
    sys.stdout.write(line.upper())
    count += 1
print(f"processed {count} lines", file=sys.stderr)
