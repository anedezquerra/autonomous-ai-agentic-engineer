# Week 1 code: foundations

All commands below are for PowerShell on Windows; they also work in bash
unless a note says otherwise. Run them from this `week-01` folder.

## Quick check

    python run_demos.py            # runs all 34 concept demos (about 15 s)
    python run_demos.py --all      # adds the timing study (about 2 min)
    python run_demos.py --show     # prints every demo's output too

A demo counts as passing when it ends the way the book shows. Two demos
end with an error on purpose (`hints.py`, `chaining.py`).

## Lesson folders

Each file has the name the book gives it. Run a demo with
`python <folder>\<file>`, or `cd` into the folder first when the book's
command does (for example `python gen_logs.py`).

### lesson-1.1-terminal-and-python

| File | What it shows |
|---|---|
| `internals.py` | the parse tree and bytecode of a tiny function (`ast`, `dis`) |
| `cli_template.py` | the skeleton every command-line tool in the book follows |
| `sysprobe.py` | the complete lab program: environment report, exit codes 0/1/2 |
| `upper.py` | a filter: stdin to stdout, the count to stderr |

Try: `python sysprobe.py PATH NOT_SET_VAR; $LASTEXITCODE` and
`"hello" | python upper.py`.

### lesson-1.2-git

| File | What it shows |
|---|---|
| `git_blob_hash.py` | reproduces Git's blob hash for `hello\n` with `hashlib` |
| `starter-files/` | `.gitignore`, `.gitattributes`, `README.md`, `CONTRACT.md` for the lab repository |
| `merge-conflict/` | the conflicted `README.md` from the lab and its resolution |

Compare: `"hello" | git hash-object --stdin` prints the same hash.

### lesson-1.3-data-model

| File | Section / experiment |
|---|---|
| `objects.py` | everything is an object |
| `aliasing.py` | names, aliasing and rebinding (Experiment 1) |
| `sharing.py` | call by sharing (Experiment 2) |
| `copies.py` | shallow vs deep copies (Experiment 3) |
| `identity.py`, `hashing.py` | identity, equality, hashability (Experiment 4) |
| `integers.py` | arbitrary precision, floor division, the 4300-digit limit (Experiment 5) |
| `floats.py`, `ledger.py`, `money.py` | binary floating point vs `Decimal` (Experiment 6) |
| `text.py` | code points, UTF-8 bytes, normalisation (Experiment 7) |
| `files.py` | explicit file encodings (Experiment 8; writes `notes.txt`) |
| `typing_demo.py` | dynamic but strong typing, truthiness |
| `FINDINGS-template.md` | the report template for the lab |

`text.py` prints emoji: use Windows Terminal, or set
`$env:PYTHONIOENCODING = "utf-8"` first if the console shows an
encoding error.

### lesson-1.4-control-flow-and-collections

| File | What it shows |
|---|---|
| `routing.py` | structural pattern matching on tool calls |
| `iteration.py` | the iterator protocol and generators |
| `builtins_demo.py` | `enumerate`, `zip(strict=True)`, `sorted`, `any`/`all` |
| `list_growth.py` | list over-allocation seen through `sys.getsizeof` |
| `dict_order.py` | dict insertion order |
| `gen_logs.py` | writes the reproducible 200,000-line `app.log` (seed 42) |
| `loglens.py` | the complete streaming log analyser |
| `memory_study.py` | peak memory: read all at once vs streaming (needs `app.log`) |
| `timing_study.py` | list vs set, `pop(0)` vs `deque` (about two minutes) |
| `review_process_all.py` | studio code-review exercise; deliberately flawed, not runnable |

Lab order, inside this folder:

    python gen_logs.py
    python loglens.py app.log
    python memory_study.py
    python timing_study.py

Hash randomisation (the three-process demo is shown in bash in the book):

    python -c "print(hash('agent'), hash(42))"
    $env:PYTHONHASHSEED = "0"; python -c "print(hash('agent'))"; Remove-Item Env:PYTHONHASHSEED

### lesson-1.5-functions-errors-testing

| File | What it shows |
|---|---|
| `params.py` | positional-only, keyword-only, `*args`, `**kwargs` |
| `defaults.py` | the mutable-default bug and its fix |
| `hints.py` | a `None` bug; run `python -m mypy hints.py` to see it caught statically |
| `scope.py` | `UnboundLocalError`, closures, `nonlocal` |
| `registry.py` | a decorator that builds a tool registry |
| `flow.py` | `try` / `except` / `else` / `finally`, exception MRO |
| `chaining.py` | an error hierarchy, `raise ... from`, `add_note`, a full traceback |
| `review_fetch_price.py` | studio code-review exercise; deliberately flawed, not runnable |

### lesson-1.6-agent-loop

| File | What it shows |
|---|---|
| `records.py` | frozen dataclasses, `Enum`, matching on class patterns |

The agent loop itself is in `week1-lab\week1\agent_loop.py`.

## week1-lab: the finished project

The project as it stands at the end of Lesson 1.6 (tag `v0.1.0` in the
book): the `week1` package, its tests, and the Lesson 1.4 scripts in
`loglens\`. Listings that the book shows in pieces (parts of `sysprobe.py`,
`loglens.py` and `agent_loop.py`) appear here only in their complete form.

    week1-lab/
      pyproject.toml, requirements.txt, README.md, CONTRACT.md
      .gitignore, .gitattributes
      week1/      __init__.py sysprobe.py loglens.py tools.py agent_loop.py
      tests/      test_sysprobe.py test_loglens.py test_tools.py test_agent_loop.py
      loglens/    gen_logs.py memory_study.py timing_study.py

Set up and test (from `week1-lab`):

    python -m venv .venv
    .venv\Scripts\Activate.ps1          # bash: source .venv/bin/activate
    python -m pip install -r requirements.txt
    python -m pytest                    # expect: 46 passed
    python -m mypy week1 tests          # expect: no issues found in 9 source files

Run the tools:

    python -m week1.sysprobe DEMO_TOKEN
    python -m week1.agent_loop                  # finishes: 8100 seconds, exit 0
    python -m week1.agent_loop 1m 1m            # stops: repeated_action, exit 1
    python -m week1.agent_loop 1m 2m 3m 4m 5m   # stops: budget_exhausted, exit 1
    cd loglens; python gen_logs.py; cd ..
    python -m week1.loglens loglens\app.log --top 3

`requirements.txt` pins only the two tools the lab installs (`pytest`,
`mypy`); `pip` installs their dependencies. The book's own
`pip freeze` output also lists those dependencies, so it is longer.

If PowerShell refuses to run `Activate.ps1`, see the troubleshooting table
in Lesson 1.5 (execution policy).
