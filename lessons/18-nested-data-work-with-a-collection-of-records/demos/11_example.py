learners = [
    {"name": "Maya", "score": 60, "tags": ["python", "ai"]},
    {"name": "Jay", "score": 65, "tags": ["python"]},
]
passing = []
for learner in learners:
    if learner["score"] >= 70:
        passing.append(learner["name"])
print(passing)
