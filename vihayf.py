
import random
import string

def generate_password(length):
    if length < 8:
        return "Password length must be at least 8!"

    characters = (
        string.ascii_letters +
        string.digits +
        string.punctuation
    )

    password = [
        random.choice(string.ascii_lowercase),
        random.choice(string.ascii_uppercase),
        random.choice(string.digits),
        random.choice(string.punctuation)
    ]

    password += random.choices(
        characters, k=length - 4
    )

    random.shuffle(password)

    return ''.join(password)


print("================================")
print("     SMART PASSWORD GENERATOR")
print("================================")

try:
    length = int(input("Enter password length: "))

    result = generate_password(length)

    print("\nYour Generated Password:")
    print(result)

except ValueError:
    print("Please enter a valid number!")
