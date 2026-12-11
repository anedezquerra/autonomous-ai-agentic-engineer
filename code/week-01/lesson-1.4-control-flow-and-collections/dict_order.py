config = {"model": "example-model", "temperature": 0.2, "max_steps": 8}
config["timeout_s"] = 30
print(list(config))
del config["temperature"]
config["temperature"] = 0.0
print(list(config))
