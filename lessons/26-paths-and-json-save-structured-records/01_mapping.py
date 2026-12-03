import json

tasks = [{"text": "Read Python", "done": False, "note": None}]
saved_text = json.dumps(tasks)
print(saved_text)
loaded = json.loads(saved_text)
print(loaded[0]["done"])
print(loaded[0]["note"])
