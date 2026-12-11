# Book code

Every program from the book, as plain files you can run instead of copying
from the PDF. Copying from a PDF often brings hidden problems: curly quotes,
non-breaking spaces, ligatures, lost indentation and line numbers. These
files have none of them:

- every file is pure ASCII: a non-ASCII character, such as the accented
  e in "cafe", is written as an escape (`"caf\u00e9"`), which Python
  turns into the same string;
- line endings are LF, with no tabs and no byte-order mark;
- each file is taken directly from the book's listings, so the code
  matches the printed text line for line.

## Layout

    code/
      README.md                  this file
      week-01/                   Week 1: foundations
        README.md                which file belongs to which lesson, how to run it
        run_demos.py             runs every concept demo and reports the result
        lesson-1.1-.../          one folder per lesson: the concept demos
        ...
        lesson-1.6-agent-loop/
        week1-lab/               the finished lab project (state after Lesson 1.6)

Each lesson folder holds the short programs from that lesson's concept
sections, under the file names the book uses (`aliasing.py`, `hints.py`,
...). Each `week1-lab` folder is the complete project students build
during the week, with its tests.

## Requirements

- Python 3.11 or newer (the book's outputs were produced with CPython 3.13).
- Git, for the lab steps that use it.
- For the lab project only: `pytest` and `mypy`, installed into a virtual
  environment from `requirements.txt` (see the week's README).

The concept demos use only the standard library.
