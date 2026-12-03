# INTENTIONAL ERROR: TypeError
def show_total(price, quantity):
    print(price * quantity)

def calculate_total(price, quantity):
    return price * quantity

shown = show_total(2, 3)
calculated = calculate_total(2, 3)
print(shown)
print(shown + 1)
