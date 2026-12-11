import pytest

from week1 import tools
from week1.agent_loop import (
    Finish,
    StopReason,
    ToolCall,
    ToolRegistry,
    default_registry,
    execute,
    main,
    run_agent,
    scripted,
    sum_durations_policy,
)


@pytest.fixture
def registry():
    return default_registry()


def test_a_scripted_plan_runs_in_order_and_finishes(registry):
    plan = [ToolCall("word_count", {"text": "plan act observe"}),
            ToolCall("calculate", {"op": "mul", "a": 3, "b": 2}),
            Finish("done")]
    result = run_agent(scripted(plan), registry)
    assert result.stop_reason is StopReason.FINISHED
    assert result.answer == "done"
    assert [step.observation for step in result.steps] == ["3", "6"]


def test_unknown_tool_becomes_an_observation_and_the_run_continues(registry):
    plan = [ToolCall("web_search", {"query": "x"}), Finish("gave up")]
    result = run_agent(scripted(plan), registry)
    assert result.stop_reason is StopReason.FINISHED
    step = result.steps[0]
    assert not step.ok
    assert "unknown tool 'web_search'" in step.observation
    assert "calculate" in step.observation          # the error lists valid tools


@pytest.mark.parametrize(
    ("args", "expected"),
    [({"op": "add", "a": 1}, "missing a required argument: 'b'"),
     ({"op": "add", "a": 1, "b": 2, "c": 3}, "got an unexpected keyword argument 'c'")],
)
def test_bad_arguments_are_reported_without_calling_the_tool(registry, args, expected):
    observation, ok = execute(registry, ToolCall("calculate", args))
    assert not ok
    assert expected in observation


def test_tool_argument_errors_become_observations(registry):
    observation, ok = execute(registry, ToolCall("calculate", {"op": "div", "a": 1, "b": 0}))
    assert (observation, ok) == ("error: division by zero", False)


def test_bugs_in_tools_propagate():
    registry = ToolRegistry()

    @registry.register
    def broken() -> str:
        """A tool with a bug: it indexes an empty list."""
        results: list[str] = []
        return results[0]

    with pytest.raises(IndexError):
        execute(registry, ToolCall("broken", {}))


def test_the_budget_stops_a_policy_that_never_finishes(registry):
    def forever(steps):
        return ToolCall("word_count", {"text": "x " * (len(steps) + 1)})

    result = run_agent(forever, registry, max_steps=4)
    assert result.stop_reason is StopReason.BUDGET_EXHAUSTED
    assert result.answer is None
    assert len(result.steps) == 4


def test_an_identical_call_stops_the_run(registry):
    call = ToolCall("parse_duration", {"text": "1m"})
    result = run_agent(scripted([call, call, Finish("unreachable")]), registry)
    assert result.stop_reason is StopReason.REPEATED_ACTION
    assert len(result.steps) == 1


def test_the_policy_receives_a_copy_of_the_history(registry):
    def vandal(steps):
        steps.clear()                       # tries to erase history
        return ToolCall("word_count", {"text": "x " * 3}) if not steps else Finish("x")

    result = run_agent(vandal, registry, max_steps=2)
    assert len(result.steps) == 1


def test_max_steps_must_be_positive(registry):
    with pytest.raises(ValueError, match="at least 1"):
        run_agent(scripted([]), registry, max_steps=0)


def test_registering_a_name_twice_is_refused():
    registry = ToolRegistry()
    registry.register(tools.word_count)
    with pytest.raises(ValueError, match="already registered"):
        registry.register(tools.word_count)


@pytest.mark.parametrize(
    ("durations", "answer"),
    [(["1h"], "1h = 3600 seconds"),
     (["1h30m", "45m"], "1h30m + 45m = 8100 seconds"),
     (["2m", "90s", "1h"], "2m + 90s + 1h = 3810 seconds")],
)
def test_sum_durations_policy(registry, durations, answer):
    result = run_agent(sum_durations_policy(durations), registry, max_steps=6)
    assert result.stop_reason is StopReason.FINISHED
    assert result.answer == answer


def test_sum_durations_policy_explains_a_tool_error(registry):
    result = run_agent(sum_durations_policy(["1h", "soon"]), registry)
    assert result.answer == "cannot answer: error: invalid duration 'soon'"


def test_main_exit_codes(capsys):
    assert main(["1h30m", "45m"]) == 0
    assert "answer: 1h30m + 45m = 8100 seconds" in capsys.readouterr().out
    assert main(["1m", "1m"]) == 1
    assert "stop: repeated_action" in capsys.readouterr().out
