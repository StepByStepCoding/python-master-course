import json
from pathlib import Path

path = Path(__file__).with_name("tasks.json")
tasks = [{"text": "Read Python", "done": False}]
with path.open("w", encoding="utf-8") as file:
    json.dump(tasks, file, indent=2)
print(f"Saved: {path.name}")
