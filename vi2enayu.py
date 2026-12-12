
import re
import string

def analyze_password(password):
    score = 0
    suggestions = []

    if len(password) >= 8:
        score += 1
    else:
        suggestions.append("Use at least 8 characters.")

    if re.search(r"[A-Z]", password):
        score += 1
    else:
        suggestions.append("Add an uppercase letter.")

    if re.search(r"[a-z]", password):
        score += 1
    else:
        suggestions.append("Add a lowercase letter.")

    if re.search(r"[0-9]", password):
        score += 1
    else:
        suggestions.append("Add a number.")

    if any(char in string.punctuation for char in password):
        score += 1
    else:
        suggestions.append("Add a special character.")

    print("\n--- PASSWORD ANALYSIS ---")
    print("Strength Score:", score, "/ 5")

    if score <= 2:
        print("Password Strength: WEAK")
    elif score <= 4:
        print("Password Strength: MEDIUM")
    else:
        print("Password Strength: STRONG")

    if suggestions:
        print("\nSuggestions:")
        for suggestion in suggestions:
            print("-", suggestion)
    else:
        print("Excellent! All basic checks passed.")

print("SMART PASSWORD STRENGTH ANALYZER")
password = input("Enter your password: ")

analyze_password(password)
