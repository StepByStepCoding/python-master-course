import json
from getpass import getpass
from pathlib import Path

def load_common_passwords(path):
    try:
        with path.open("r", encoding="utf-8") as file:
            text = file.read()
    except FileNotFoundError:
        print("common-passwords.txt not found. Skipping the common-password check.")
        return set()
    common = set()
    for line in text.splitlines():
        word = line.strip().lower()
        if word != "":
            common.add(word)
    return common

def count_character_types(password):
    has_lower = False
    has_upper = False
    has_digit = False
    has_symbol = False
    for character in password:
        if character.islower():
            has_lower = True
        elif character.isupper():
            has_upper = True
        elif character.isdigit():
            has_digit = True
        else:
            has_symbol = True
    types = 0
    for found in [has_lower, has_upper, has_digit, has_symbol]:
        if found:
            types += 1
    return types

def check_password(password, common):
    if password.lower() in common:
        return "Weak", ["It is on the common-password list."]
    tips = []
    score = 0
    if len(password) >= 16:
        score += 3
    elif len(password) >= 12:
        score += 2
    elif len(password) >= 8:
        score += 1
        tips.append("Make it 12 characters or longer.")
    else:
        tips.append("It is shorter than 8 characters.")
    if count_character_types(password) >= 3:
        score += 1
    elif len(password) < 16:
        tips.append("Mix lowercase, uppercase, digits and symbols, or make it longer.")
    if score >= 3:
        return "Strong", tips
    if score == 2:
        return "Fair", tips
    return "Weak", tips

def load_history(path):
    try:
        with path.open("r", encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        print("password-checks.json is not valid JSON. Fix or remove it, then try again.")
        return None

def main():
    common_path = Path(__file__).with_name("common-passwords.txt")
    history_path = Path(__file__).with_name("password-checks.json")
    common = load_common_passwords(common_path)
    history = load_history(history_path)
    if history is None:
        return
    while True:
        password = getpass("Password to check (blank to finish): ")
        if password == "":
            break
        rating, tips = check_password(password, common)
        print(f"Rating: {rating}")
        for tip in tips:
            print(f"- {tip}")
        history.append({"length": len(password), "rating": rating})
    try:
        with history_path.open("w", encoding="utf-8") as file:
            json.dump(history, file, indent=2)
    except OSError:
        print("Could not save password-checks.json.")
        return
    print(f"Saved {len(history)} results. No passwords were saved.")

main()
