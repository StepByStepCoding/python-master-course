def greet(name, punctuation="!"):
    return f"Hi, {name}{punctuation}"

print(greet("Maya"))
print(greet("Jay", "?"))
print(greet(name="Alex", punctuation="."))
