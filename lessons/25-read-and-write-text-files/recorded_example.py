lines = ["Read a lesson", "Try the exercise", "Check the result"]
with open("journal.txt", "w", encoding="utf-8") as file:
    for line in lines:
        file.write(line + "\n")
with open("journal.txt", "r", encoding="utf-8") as file:
    for number, line in enumerate(file, start=1):
        print(f"{number}: {line}", end="")
