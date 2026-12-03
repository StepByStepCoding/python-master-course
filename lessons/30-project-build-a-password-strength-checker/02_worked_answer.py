import json
from pathlib import Path

def summarize(history):
    counts = {"Weak": 0, "Fair": 0, "Strong": 0}
    for result in history:
        rating = result["rating"]
        counts[rating] += 1
    return counts

path = Path(__file__).with_name("password-checks.json")
try:
    with path.open("r", encoding="utf-8") as file:
        history = json.load(file)
except FileNotFoundError:
    history = []
    print("No saved checks yet. Run the password checker first.")
except json.JSONDecodeError:
    history = None
    print("password-checks.json is not valid JSON.")

if history is not None:
    counts = summarize(history)
    print(f"Checks saved: {len(history)}")
    for rating in counts:
        print(f"{rating}: {counts[rating]}")
