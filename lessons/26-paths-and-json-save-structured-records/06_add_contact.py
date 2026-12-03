import json
from pathlib import Path

path = Path(__file__).with_name("contacts.json")
with path.open("r", encoding="utf-8") as file:
    contacts = json.load(file)
contacts.append({"name": "Ana", "email": "ana@example.com"})
with path.open("w", encoding="utf-8") as file:
    json.dump(contacts, file, indent=2)
print(f"Saved {len(contacts)} contacts")
