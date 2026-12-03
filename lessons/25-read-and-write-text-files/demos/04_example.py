with open("notes.txt", "a", encoding="utf-8") as file:
    file.write("Review functions\n")
with open("notes.txt", "r", encoding="utf-8") as file:
    for number, line in enumerate(file, start=1):
        print(f"{number}: {line}", end="")
