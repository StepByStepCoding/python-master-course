# INTENTIONAL ERROR: FileNotFoundError
with open("missing-note.txt", "r", encoding="utf-8") as file:
    print(file.read())
