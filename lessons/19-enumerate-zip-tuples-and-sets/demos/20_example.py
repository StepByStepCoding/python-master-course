topics = ["strings", "loops", "files"]
scores = [80, 90, 85]
scores.pop()
labels = ["Python", "AI", "Python"]
for number, topic in enumerate(topics, start=1):
    print(number, topic)
for topic, score in zip(topics, scores):
    print(f"{topic}: {score}")
print(f"Distinct labels: {len(set(labels))}")
