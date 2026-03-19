import string
import random
import math

def calculate_entropy(password):
    pool = 0

    if any(c.islower() for c in password):
        pool += 26
    if any(c.isupper() for c in password):
        pool += 26
    if any(c.isdigit() for c in password):
        pool += 10
    if any(c in string.punctuation for c in password):
        pool += len(string.punctuation)

    return len(password) * math.log2(pool) if pool > 0 else 0


def check_strength(password):
    suggestions = []

    if len(password) < 8:
        suggestions.append("Use at least 8 characters")

    if not any(c.islower() for c in password):
        suggestions.append("Add lowercase letters")

    if not any(c.isupper() for c in password):
        suggestions.append("Add uppercase letters")

    if not any(c.isdigit() for c in password):
        suggestions.append("Include numbers")

    if not any(c in string.punctuation for c in password):
        suggestions.append("Include special characters")

    entropy = calculate_entropy(password)

    if entropy < 28:
        strength = "Weak"
    elif entropy < 36:
        strength = "Moderate"
    elif entropy < 60:
        strength = "Strong"
    else:
        strength = "Very Strong"

    return strength, entropy, suggestions


def generate_password(length=12):
    all_chars = string.ascii_letters + string.digits + string.punctuation
    return ''.join(random.choice(all_chars) for _ in range(length))


# MAIN
password = input("Enter password: ")

strength, entropy, suggestions = check_strength(password)

print(f"\nStrength: {strength}")
print(f"Entropy: {entropy:.2f} bits")

if suggestions:
    print("\nSuggestions to improve:")
    for s in suggestions:
        print(f"- {s}")
else:
    print("\nGood password 👍")

choice = input("\nGenerate strong password? (y/n): ").lower()

if choice == 'y':
    print("Suggested password:", generate_password())