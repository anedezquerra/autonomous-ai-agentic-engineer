"""week1.agent_loop: a deterministic, tested tool-calling loop.

A policy looks at the steps taken so far and chooses the next action:
call a tool, or finish with an answer. The loop executes tool calls
through a registry, turns tool errors into observations, and always stops
for a stated reason. In Week 4 a language model becomes the policy;
everything else stays.

Usage:
    python -m week1.agent_loop [DURATION ...]     (default: 1h30m 45m)

Exit codes:
    0  the policy finished with an answer
    1  the run stopped for any other reason
"""

import inspect
import sys
from collections.abc import Callable
from dataclasses import dataclass
from enum import Enum

from week1 import tools


@dataclass(frozen=True)
class ToolCall:
    tool: str
    args: dict[str, object]


@dataclass(frozen=True)
class Finish:
    answer: str


Action = ToolCall | Finish


@dataclass(frozen=True)
class Step:
    number: int
    call: ToolCall
    observation: str
    ok: bool


class StopReason(Enum):
    FINISHED = "finished"
    BUDGET_EXHAUSTED = "budget_exhausted"
    REPEATED_ACTION = "repeated_action"


@dataclass(frozen=True)
class RunResult:
    stop_reason: StopReason
    answer: str | None
    steps: list[Step]


Policy = Callable[[list[Step]], Action]


@dataclass(frozen=True)
class ToolSpec:
    name: str
    func: Callable[..., object]
    description: str


class ToolRegistry:
    """Maps tool names to functions and their descriptions."""

    def __init__(self) -> None:
        self._specs: dict[str, ToolSpec] = {}

    def register(self, func: Callable[..., object]) -> Callable[..., object]:
        """Decorator-style registration; the docstring's first line describes the tool."""
        if func.__name__ in self._specs:
            raise ValueError(f"tool {func.__name__!r} is already registered")
        doc = (func.__doc__ or "").strip().splitlines()
        self._specs[func.__name__] = ToolSpec(func.__name__, func, doc[0] if doc else "")
        return func

    def get(self, name: str) -> ToolSpec | None:
        return self._specs.get(name)

    def names(self) -> list[str]:
        return sorted(self._specs)

    def describe(self) -> list[str]:
        """One line per tool: name, signature, description. What a model will read."""
        return [f"{spec.name}{inspect.signature(spec.func)}: {spec.description}"
                for spec in (self._specs[name] for name in self.names())]


def default_registry() -> ToolRegistry:
    registry = ToolRegistry()
    for func in (tools.calculate, tools.parse_duration, tools.word_count):
        registry.register(func)
    return registry


def execute(registry: ToolRegistry, call: ToolCall) -> tuple[str, bool]:
    """Run one tool call. Return (observation, ok). Bugs in tools propagate."""
    spec = registry.get(call.tool)
    if spec is None:
        return f"error: unknown tool {call.tool!r}; available: {registry.names()}", False
    try:
        inspect.signature(spec.func).bind(**call.args)
    except TypeError as exc:
        return f"error: bad arguments for {call.tool!r}: {exc}", False
    try:
        result = spec.func(**call.args)
    except tools.ToolArgumentError as exc:
        return f"error: {exc}", False
    return str(result), True


def run_agent(policy: Policy, registry: ToolRegistry, max_steps: int = 5) -> RunResult:
    """Ask the policy for actions until it finishes or a limit stops the run."""
    if max_steps < 1:
        raise ValueError("max_steps must be at least 1")
    steps: list[Step] = []
    seen: set[tuple[str, str]] = set()
    for number in range(1, max_steps + 1):
        action = policy(list(steps))           # a copy: the policy cannot edit history
        match action:
            case Finish(answer=answer):
                return RunResult(StopReason.FINISHED, answer, steps)
            case ToolCall(tool=name, args=args):
                key = (name, repr(sorted(args.items())))
                if key in seen:
                    return RunResult(StopReason.REPEATED_ACTION, None, steps)
                seen.add(key)
                observation, ok = execute(registry, action)
                steps.append(Step(number, action, observation, ok))
    return RunResult(StopReason.BUDGET_EXHAUSTED, None, steps)


def scripted(plan: list[Action]) -> Policy:
    """A policy that replays a fixed plan, then finishes."""
    def policy(steps: list[Step]) -> Action:
        if len(steps) < len(plan):
            return plan[len(steps)]
        return Finish("plan complete")
    return policy


def sum_durations_policy(durations: list[str]) -> Policy:
    """Convert each duration to seconds, add them up, and answer.

    The policy reacts to observations: it reads earlier results to build the
    next call, and it gives up with an explanation if a tool reports an error.
    """
    if not durations:
        raise ValueError("at least one duration is required")
    n = len(durations)

    def policy(steps: list[Step]) -> Action:
        if steps and not steps[-1].ok:
            return Finish(f"cannot answer: {steps[-1].observation}")
        if len(steps) < n:                                   # phase 1: convert
            return ToolCall("parse_duration", {"text": durations[len(steps)]})
        seconds = [int(step.observation) for step in steps[:n]]
        additions = steps[n:]                                # phase 2: add up
        total = int(float(additions[-1].observation)) if additions else seconds[0]
        included = 1 + len(additions)                        # durations in total
        if included < n:
            return ToolCall("calculate", {"op": "add", "a": total, "b": seconds[included]})
        return Finish(f"{' + '.join(durations)} = {total} seconds")

    return policy


def format_trace(result: RunResult) -> list[str]:
    lines = []
    for step in result.steps:
        marker = "ok " if step.ok else "ERR"
        lines.append(f"step {step.number} {marker} {step.call.tool}({step.call.args}) "
                     f"-> {step.observation}")
    lines.append(f"stop: {result.stop_reason.value}")
    if result.answer is not None:
        lines.append(f"answer: {result.answer}")
    return lines


def main(argv: list[str]) -> int:
    durations = argv or ["1h30m", "45m"]
    registry = default_registry()
    result = run_agent(sum_durations_policy(durations), registry, max_steps=6)
    for line in format_trace(result):
        print(line)
    return 0 if result.stop_reason is StopReason.FINISHED else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
