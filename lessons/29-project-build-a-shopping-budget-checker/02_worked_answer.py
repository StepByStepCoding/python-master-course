from pathlib import Path

def read_whole_number(prompt, minimum):
    while True:
        try:
            value = int(input(prompt))
        except ValueError:
            print("Enter a whole number.")
            continue
        if value < minimum:
            print(f"Enter {minimum} or more.")
            continue
        return value

def read_basket():
    basket = []
    while True:
        name = input("Item name (blank to finish): ").strip()
        if name == "":
            return basket
        price = read_whole_number("Unit price (whole dollars): ", 1)
        quantity = read_whole_number("Quantity: ", 1)
        basket.append({"name": name, "price": price, "quantity": quantity})

def build_receipt(basket, budget):
    lines = ["SHOPPING BASKET"]
    total = 0
    if len(basket) == 0:
        lines.append("Your basket is empty.")
    for item in basket:
        subtotal = item["price"] * item["quantity"]
        total += subtotal
        lines.append(f"{item['name']}: {item['quantity']} x ${item['price']} = ${subtotal}")
    lines.append(f"Total: ${total}")
    lines.append(f"Budget: ${budget}")
    if total > budget:
        lines.append(f"Over budget by ${total - budget}.")
    else:
        lines.append(f"Within budget. Remaining: ${budget - total}.")
    return "\n".join(lines)

def main():
    budget = read_whole_number("Budget (whole dollars): ", 0)
    basket = read_basket()
    receipt = build_receipt(basket, budget)
    print(receipt)
    path = Path(__file__).with_name("receipt.txt")
    try:
        with path.open("w", encoding="utf-8") as file:
            file.write(receipt + "\n")
    except OSError:
        print("Could not save receipt.txt. The report is still shown above.")
        return
    print("Saved: receipt.txt")

basket = [
    {"name": "Notebook", "price": 12, "quantity": 2},
    {"name": "Pen", "price": 8, "quantity": 1},
    {"name": "Cable", "price": 15, "quantity": 1},
    {"name": "Mouse", "price": 10, "quantity": 1},
]
print(build_receipt(basket, 60))
print(build_receipt([], 60))
