try:
    with open("missing-note.txt", "r", encoding="utf-8") as file:
        print(file.read())
except FileNotFoundError:
    print("That note file does not exist.")
