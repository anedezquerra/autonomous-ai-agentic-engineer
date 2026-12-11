plan = ["search", "summarise"]
backup = plan            # a second name for the SAME list
backup.append("email")
print("plan  :", plan)
print("same object?", plan is backup)

backup = backup + ["archive"]   # + builds a NEW list; backup is rebound
print("plan  :", plan)
print("backup:", backup)
print("same object?", plan is backup)

steps = plan
steps += ["log"]                # += on a list mutates in place
print("plan  :", plan)

count = 1
alias = count
alias += 1                      # ints are immutable: += rebinds
print("count :", count, "alias:", alias)
