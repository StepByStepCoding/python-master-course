learners = [
    {"name": "Maya", "score": 80, "tags": ["python", "ai"]},
    {"name": "Jay", "score": 65, "tags": ["python"]},
]
learners[1]["score"] = 75
for learner in learners:
    print(learner["name"], learner["score"])
