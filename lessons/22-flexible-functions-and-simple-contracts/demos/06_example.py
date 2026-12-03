def discounted_price(price, discount=0):
    if price < 0 or discount < 0 or discount > 100:
        return None
    return price * (1 - discount / 100)

result = discounted_price(100, discount=100)
if result is None:
    print("Check price and discount")
else:
    print(f"Price: {result:.2f}")
