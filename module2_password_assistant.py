# SDS 105 — Algorithms & Programming I
#  Module 2: Password Generator & Strength Checker (Starter)
# Author: Zhaiyk Mussakhan
# Instructor: (Dossymova Zhibek)

# Purpose
# Design a console tool that checks the strength of a user-entered password
# and can generate a strong password that satisfies all required rules.

SYMBOLS = "!@#$%^&*+-"
def check_strength(pw):
    has_upper = False
    has_lower = False
    has_digit = False
    has_symbol = False
    has_length = len(pw) >= 8

    for char in pw:
        if char.isupper():
            has_upper = True
        elif char.islower():
            has_lower = True
        elif char.isdigit():
            has_digit = True
        elif char in SYMBOLS:
            has_symbol = True
    return {
        'length': has_length,
        'upper': has_upper,
        'lower': has_lower,
        'digit': has_digit,
        'symbol': has_symbol
    }
def suggestions_for(pw):
    strength = check_strength(pw)
    suggestions = []

    if not strength['length']:
        suggestions.append("Password should be at least 8 characters long")
    if not strength['upper']:
        suggestions.append("Add at least one uppercase letter (A-Z)")
    if not strength['lower']:
        suggestions.append("Add at least one lowercase letter (a-z)")
    if not strength['digit']:
        suggestions.append("Add at least one digit (0-9)")
    if not strength['symbol']:
        suggestions.append(f"Add at least one symbol from {SYMBOLS}")

    return suggestions


def generate_password(length):
    import random

    if length < 8:
        length = 8

    uppercase = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    lowercase = "abcdefghijklmnopqrstuvwxyz"
    digits = "0123456789"
    symbols = SYMBOLS
    all_chars = uppercase + lowercase + digits + symbols

    password_chars = [
        random.choice(uppercase),
        random.choice(lowercase),
        random.choice(digits),
        random.choice(symbols)
    ]

    remaining_length = length - 4
    for _ in range(remaining_length):
        password_chars.append(random.choice(all_chars))

    random.shuffle(password_chars)
    return ''.join(password_chars)


def print_strength_report(password):
    print("\n" + "=" * 50)
    print("PASSWORD STRENGTH REPORT")
    print("=" * 50)

    results = check_strength(password)

    print("\nCRITERIA CHECKLIST:")
    print(f"✓ Length ≥ 8 characters: {'PASS' if results['length'] else 'FAIL'}")
    print(f"✓ Contains uppercase: {'PASS' if results['upper'] else 'FAIL'}")
    print(f"✓ Contains lowercase: {'PASS' if results['lower'] else 'FAIL'}")
    print(f"✓ Contains digits: {'PASS' if results['digit'] else 'FAIL'}")
    print(f"✓ Contains symbols: {'PASS' if results['symbol'] else 'FAIL'}")

    all_pass = all(results.values())
    verdict = "STRONG" if all_pass else "WEAK"

    print(f"\nOVERALL VERDICT: {verdict}")

    if not all_pass:
        print("\nSUGGESTIONS FOR IMPROVEMENT:")
        for suggestion in suggestions_for(password):
            print(f"• {suggestion}")

    print("=" * 50)


def password_assistant_menu():
    while True:
        print("\nPassword Assistant")
        print("-----------------")
        print("1) Enter a password to check")
        print("2) Generate a strong password")
        print("3) Return to Main Menu")

        choice = input("\nEnter your choice (1-3): ").strip()

        if choice == "1":
            password = input("Enter password to check: ")
            print_strength_report(password)
        elif choice == "2":
            try:
                length = int(input("Enter desired password length (minimum 8): "))
                if length < 8:
                    length = 8
                    print("Length set to minimum 8 characters")

                password = generate_password(length)
                print(f"\nGenerated password: {password}")
                print_strength_report(password)
            except ValueError:
                print("Please enter a valid number")
        elif choice == "3":
            break
        else:
            print("Please enter 1, 2, or 3")

def main():
    password_assistant_menu()
if __name__ == "__main__":
    main()