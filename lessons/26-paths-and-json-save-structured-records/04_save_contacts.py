import json
from pathlib import Path

path = Path(__file__).with_name("contacts.json")
contacts = [
    {"name": "Maya", "email": "maya@example.com"},
    {"name": "Jay", "email": "jay@example.com"},
]
with path.open("w", encoding="utf-8") as file:
    json.dump(contacts, file, indent=2)
print("Contacts saved")
