import re

def check_password_strength(password):
    strength = 0
    feedback = []

    if len(password) >= 12:
        strength += 1
    else:
        feedback.append("Increase length to at least 12 characters.")

    if re.search(r"[A-Z]", password) and re.search(r"[a-z]", password):
        strength += 1
    else:
        feedback.append("Mix uppercase and lowercase letters.")

    if re.search(r"\d", password):
        strength += 1
    else:
        feedback.append("Include at least one number.")

    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        strength += 1
    else:
        feedback.append("Add a special character.")

    return strength, feedback

# Example Usage
pwd = input("Enter password to test: ")
score, tips = check_password_strength(pwd)
print(f"Strength Score: {score}/4")
for tip in tips:
    print(f"- {tip}")
