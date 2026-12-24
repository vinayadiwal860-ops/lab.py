
import random
import string

def generate_password(length, use_digits, use_symbols):
    characters = string.ascii_letters

    if use_digits:
        characters += string.digits

    if use_symbols:
        characters += string.punctuation

    if length < 4:
        return "Password length must be at least 4!"

    password = ''.join(random.choice(characters) for _ in range(length))
    return password


def check_strength(password):
    score = 0

    if len(password) >= 8:
        score += 1
    if any(c.isupper() for c in password):
        score += 1
    if any(c.islower() for c in password):
        score += 1
    if any(c.isdigit() for c in password):
        score += 1
    if any(c in string.punctuation for c in password):
        score += 1

    if score <= 2:
        return "Weak"
    elif score <= 4:
        return "Medium"
    else:
        return "Strong"


print("================================")
print("     SMART PASSWORD GENERATOR")
print("================================")

length = int(input("Enter password length: "))

digits = input("Include numbers? (y/n): ").lower() == 'y'
symbols = input("Include symbols? (y/n): ").lower() == 'y'

password = generate_password(length, digits, symbols)

print("\nGenerated Password:", password)

if not password.startswith("Password length"):
    print("Password Strength:", check_strength(password))

print("\nPassword generated successfully!")
