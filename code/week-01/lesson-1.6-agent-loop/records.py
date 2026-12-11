from dataclasses import FrozenInstanceError, dataclass
from enum import Enum


@dataclass(frozen=True)
class ToolCall:
    tool: str
    args: dict[str, object]


class StopReason(Enum):
    FINISHED = "finished"
    BUDGET_EXHAUSTED = "budget_exhausted"


call = ToolCall("parse_duration", {"text": "45m"})
print(call)
print(call == ToolCall("parse_duration", {"text": "45m"}))
try:
    call.tool = "calculate"
except FrozenInstanceError as exc:
    print("FrozenInstanceError:", exc)

match call:
    case ToolCall(tool="parse_duration", args={"text": str(text)}):
        print("would parse", text)

reason = StopReason("budget_exhausted")
print(reason, reason.value, reason is StopReason.BUDGET_EXHAUSTED)
