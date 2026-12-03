learners = [
    {"name": "Maya", "score": 80, "tags": ["python", "ai"]},
    {"name": "Jay", "score": 65, "tags": ["python"]},
]
passing = []
for learner in learners:
    if learner["score"] >= 70:
        passing.append(learner["name"])
print(passing)
learners[1]["score"] = 75
print(passing)
# run the filter again
passing = []
for learner in learners:
    if learner["score"] >= 70:
        passing.append(learner["name"])
print(passing)
