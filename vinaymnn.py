
import random
import string

def generate_password(length):
    characters = (
        string.ascii_letters +
        string.digits +
        string.punctuation
    )

    password = ''.join(
        random.choice(characters)
        for _ in range(length)
    )

    return password


def check_strength(password):
    score = 0

    if any(c.islower() for c in password):
        score += 1
    if any(c.isupper() for c in password):
        score += 1
    if any(c.isdigit() for c in password):
        score += 1
    if any(c in string.punctuation for c in password):
        score += 1
    if len(password) >= 12:
        score += 1

    if score <= 2:
        return "Weak"
    elif score <= 4:
        return "Medium"
    else:
        return "Strong"


print("===== SMART PASSWORD GENERATOR =====")

try:
    length = int(input("Enter password length (minimum 8): "))

    if length < 8:
        print("Please enter at least 8 characters.")
    else:
        password = generate_password(length)

        print("\nGenerated Password:", password)
        print("Password Strength:", check_strength(password))

except ValueError:
    print("Please enter a valid number.")
