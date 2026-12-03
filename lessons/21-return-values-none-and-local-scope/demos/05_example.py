def describe_score(score):
    if score < 0:
        return "Invalid score"
    return "Score accepted"

print(describe_score(-1))
print(describe_score(80))
