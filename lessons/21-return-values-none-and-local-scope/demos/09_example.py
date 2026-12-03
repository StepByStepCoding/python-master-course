def passes(score):
    return score >= 70

for score in [69, 70, 71]:
    result = passes(score)
    if result:
        print(score, "Pass")
    else:
        print(score, "Keep practising")
