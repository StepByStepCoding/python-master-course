def greet(name: str, punctuation: str = "!") -> str:
    """Return a short greeting using the requested punctuation."""
    return f"Hi, {name}{punctuation}"

print(greet("Maya"))
print(greet(42))
