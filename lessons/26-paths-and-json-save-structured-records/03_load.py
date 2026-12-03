import json
from pathlib import Path

path = Path(__file__).with_name("tasks.json")
try:
    with path.open("r", encoding="utf-8") as file:
        tasks = json.load(file)
except FileNotFoundError:
    tasks = []
    print("No saved file yet")
except json.JSONDecodeError:
    tasks = None
    print("Saved file is not valid JSON; keep it for repair")

if tasks is not None:
    print(tasks)
