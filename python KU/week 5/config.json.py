import json

with open("config.json", "r") as file:
    config = json.load(file)

print(config["application_name"])
print(config["version"])
print(config["settings"])
