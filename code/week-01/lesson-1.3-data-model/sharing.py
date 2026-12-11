def add_step(steps: list[str], step: str) -> None:
    steps.append(step)          # mutates the caller's object


def replace_steps(steps: list[str]) -> None:
    steps = ["reset"]           # rebinds the local name only


plan = ["search"]
add_step(plan, "summarise")
replace_steps(plan)
print(plan)
