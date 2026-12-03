import json
from pathlib import Path

path = Path(__file__).with_name("contacts.json")
with path.open("r", encoding="utf-8") as file:
    contacts = json.load(file)
for contact in contacts:
    print(contact["name"])
