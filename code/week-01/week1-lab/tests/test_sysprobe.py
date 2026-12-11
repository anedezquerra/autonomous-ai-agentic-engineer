import sys

from week1 import sysprobe


def test_missing_env_vars_reports_only_the_missing_names(monkeypatch):
    monkeypatch.setenv("DEMO_TOKEN", "example-value")
    monkeypatch.delenv("DEMO_MISSING", raising=False)
    assert sysprobe.missing_env_vars(["DEMO_TOKEN", "DEMO_MISSING"]) == ["DEMO_MISSING"]


def test_secret_values_are_never_printed(monkeypatch, capsys):
    monkeypatch.setenv("DEMO_TOKEN", "example-value")
    sysprobe.main(["DEMO_TOKEN"])
    captured = capsys.readouterr()
    assert "example-value" not in captured.out + captured.err


def test_unknown_option_is_a_usage_error(capsys):
    assert sysprobe.main(["--bogus"]) == sysprobe.EXIT_USAGE
    assert "unknown option --bogus" in capsys.readouterr().err


def test_in_virtualenv_compares_the_two_prefixes(monkeypatch):
    monkeypatch.setattr(sys, "prefix", "/labs/week1-lab/.venv")
    monkeypatch.setattr(sys, "base_prefix", "/usr")
    assert sysprobe.in_virtualenv() is True
    monkeypatch.setattr(sys, "prefix", "/usr")
    assert sysprobe.in_virtualenv() is False
