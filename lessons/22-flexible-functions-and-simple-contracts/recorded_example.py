def join_names(first: str, second: str, separator: str = " ") -> str:
    """Join two names using the requested separator."""
    return first + separator + second

print(join_names("Maya", "Jay"))
print(join_names("Maya", "Jay", separator="/"))
