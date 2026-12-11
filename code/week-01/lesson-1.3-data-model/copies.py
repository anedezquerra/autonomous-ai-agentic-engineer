import copy

memory = {"user": "ada", "facts": ["likes tea"]}

shallow = copy.copy(memory)
deep = copy.deepcopy(memory)

shallow["user"] = "alan"
shallow["facts"].append("works at night")

print("memory :", memory)
print("shallow:", shallow)
print("deep   :", deep)
print(memory["facts"] is shallow["facts"], memory["facts"] is deep["facts"])
