while True:
    try:
        number = int(input("Positive whole number: "))
    except ValueError:
        print("Enter a whole number.")
        continue

    if number <= 0:
        print("Enter a number greater than zero.")
        continue
    break

print(f"Accepted: {number}")
