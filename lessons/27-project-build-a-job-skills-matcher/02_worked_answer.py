def clean_skills(text):
    skills = set()
    for part in text.split(","):
        skill = part.strip().lower()
        if skill != "":
            skills.add(skill)
    return skills

def compare_skills(skills, required):
    if len(required) == 0:
        return None
    matched = []
    missing = []
    for skill in sorted(required):
        if skill in skills:
            matched.append(skill)
        else:
            missing.append(skill)
    percentage = len(matched) / len(required) * 100
    return {"matched": matched, "missing": missing, "percentage": percentage}

def main():
    required = clean_skills("Python, SQL, Git, FastAPI")
    skills = clean_skills(input("Your skills, separated by commas: "))
    result = compare_skills(skills, required)
    if result is None:
        print("Add at least one job requirement before comparing.")
        return
    print("Matched:", ", ".join(result["matched"]) or "None")
    print("Missing:", ", ".join(result["missing"]) or "None")
    print(f"Skills matched: {result['percentage']:.1f}%")

required = clean_skills("Python, SQL, Excel")
for text in ["Python, Git", "Python, Git, SQL"]:
    result = compare_skills(clean_skills(text), required)
    print("Matched:", ", ".join(result["matched"]) or "None")
    print("Missing:", ", ".join(result["missing"]) or "None")
    print(f"Skills matched: {result['percentage']:.1f}%")
