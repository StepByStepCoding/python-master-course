def clean_name(raw):
    return raw.strip()

def greet(name):
    return f"Hi, {name}!"

cleaned = clean_name("  Maya  ")
message = greet(cleaned)
print(message)
