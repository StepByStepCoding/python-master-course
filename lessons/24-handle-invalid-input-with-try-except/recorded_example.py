def read_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Enter a number.")

left = read_number("First number: ")
right = read_number("Second number: ")
operator = input("Operator (+, -, *, /): ").strip()

if operator == "+":
    print(f"Result: {left + right}")
elif operator == "-":
    print(f"Result: {left - right}")
elif operator == "*":
    print(f"Result: {left * right}")
elif operator == "/":
    if right == 0:
        print("Cannot divide by zero.")
    else:
        print(f"Result: {left / right}")
else:
    print("Choose +, -, * or /.")
