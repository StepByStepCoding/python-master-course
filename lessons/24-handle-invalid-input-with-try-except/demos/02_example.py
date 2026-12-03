raw = input("Whole number: ")
try:
    number = int(raw)
except ValueError:
    print("Enter a whole number.")
