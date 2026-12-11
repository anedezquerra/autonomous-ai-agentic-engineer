# week1-tools

Command-line tools from Week 1 of the agentic engineering roadmap:

- `week1.sysprobe`: report facts about the Python process; check
  required environment variables (exit 0 ok, 1 check failed, 2 usage).
- `week1.loglens`: stream and summarise an agent log (exit 0 ok,
  1 unreadable file, 2 usage).
- `week1.tools`: deterministic tools (calculate, parse_duration,
  word_count) for the Week 1 agent loop.

## Setup (Python 3.11+)

    python -m venv .venv
    .venv\Scripts\Activate.ps1        # bash: source .venv/bin/activate
    python -m pip install -r requirements.txt

## Usage

    python -m week1.sysprobe DEMO_TOKEN
    python -m week1.loglens loglens/app.log --top 3

## Tests

    python -m pytest
    python -m mypy week1
