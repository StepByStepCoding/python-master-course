products = [
    {"name": "Pen", "price": 4.0},
    {"name": "Notebook", "price": 4.0},
    {"name": "Card", "price": 1.5},
]
total = 0
if not products:
    print("No products")
else:
    most_expensive = products[0]
    for product in products:
        total = total + product["price"]
        if product["price"] > most_expensive["price"]:
            most_expensive = product
    print("Total:", total)
    print("Most expensive:", most_expensive["name"])
