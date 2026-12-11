import pytest

from week1.tools import (
    ToolArgumentError,
    ToolError,
    calculate,
    parse_duration,
    word_count,
)


@pytest.mark.parametrize(
    ("op", "a", "b", "expected"),
    [("add", 2, 3, 5), ("sub", 2, 3, -1), ("mul", 4, 2.5, 10.0), ("div", 7, 2, 3.5)],
)
def test_calculate(op, a, b, expected):
    assert calculate(op, a, b) == expected


def test_float_results_are_compared_approximately():
    assert calculate("add", 0.1, 0.2) == pytest.approx(0.3)


def test_division_by_zero_is_an_argument_error():
    with pytest.raises(ToolArgumentError, match="division by zero") as info:
        calculate("div", 1, 0)
    assert isinstance(info.value.__cause__, ZeroDivisionError)


def test_unknown_operation_lists_the_valid_ones():
    with pytest.raises(ToolArgumentError, match=r"expected one of \['add'"):
        calculate("pow", 2, 8)


def test_argument_errors_are_tool_errors():
    assert issubclass(ToolArgumentError, ToolError)


@pytest.mark.parametrize(
    ("text", "seconds"),
    [("90s", 90), ("2m", 120), ("1h30m", 5400), ("1h0m5s", 3605), (" 2M ", 120)],
)
def test_parse_duration(text, seconds):
    assert parse_duration(text) == seconds


@pytest.mark.parametrize("text", ["", "90", "m", "1h1h", "30m1h", "1.5h", "ten minutes"])
def test_parse_duration_rejects_invalid_text(text):
    with pytest.raises(ToolArgumentError):
        parse_duration(text)


def test_word_count():
    assert word_count("  plan   act\nobserve ") == 3
