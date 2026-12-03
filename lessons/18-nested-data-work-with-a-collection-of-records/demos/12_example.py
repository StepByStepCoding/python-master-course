learners = []
passing = []
for learner in learners:
    if learner["score"] >= 70:
        passing.append(learner["name"])
print(passing)
