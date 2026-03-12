import json

def load_workflows():
    with open("config/workflows.json", "r") as file:
        workflows = json.load(file)

    return workflows