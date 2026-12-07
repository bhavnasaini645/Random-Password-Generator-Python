
# RANDOM PASSWORD GENERATOR
# Python Programming Internship Project

import random
import string


def generate_password(length, use_upper, use_lower,
                      use_digits, use_symbols):

    characters = ""
    required_characters = []

    if use_upper:
        characters += string.ascii_uppercase
        required_characters.append(
            random.choice(string.ascii_uppercase)
        )

    if use_lower:
        characters += string.ascii_lowercase
        required_characters.append(
            random.choice(string.ascii_lowercase)
        )

    if use_digits:
        characters += string.digits
        required_characters.append(
            random.choice(string.digits)
        )

    if use_symbols:
        characters += string.punctuation
        required_characters.append(
            random.choice(string.punctuation)
        )

    remaining_length = length - len(required_characters)

    password_characters = required_characters + [
        random.choice(characters)
        for _ in range(remaining_length)
    ]

    random.shuffle(password_characters)

    return "".join(password_characters)


def main():

    print("=" * 40)
    print("    RANDOM PASSWORD GENERATOR")
    print("=" * 40)

    while True:

        try:
            length = int(input(
                "\nEnter password length (minimum 8): "
            ))

            if length < 8:
                print("Error: Minimum length must be 8.")
                continue

        except ValueError:
            print("Error: Enter a valid number.")
            continue

        print("\nChoose character types:")
        print("1. Uppercase letters (A-Z)")
        print("2. Lowercase letters (a-z)")
        print("3. Numbers (0-9)")
        print("4. Symbols (!@#$ etc.)")

        try:
            upper = int(input("Include uppercase? (1=Yes, 0=No): "))
            lower = int(input("Include lowercase? (1=Yes, 0=No): "))
            digits = int(input("Include numbers? (1=Yes, 0=No): "))
            symbols = int(input("Include symbols? (1=Yes, 0=No): "))

            choices = [upper, lower, digits, symbols]

            if any(choice not in (0, 1) for choice in choices):
                print("Error: Enter only 1 or 0.")
                continue

            selected = sum(choices)

            if selected < 2:
                print("Error: Select at least 2 character types.")
                continue

            if selected > length:
                print("Error: Password length is too short for selections.")
                continue

        except ValueError:
            print("Error: Enter only numeric choices.")
            continue

        password = generate_password(
            length, upper, lower, digits, symbols
        )

        print("\n" + "=" * 40)
        print("YOUR GENERATED PASSWORD:")
        print(password)
        print("=" * 40)

        again = input(
            "\nGenerate another password? (yes/no): "
        ).lower()

        if again != "yes":
            print("Thank you for using Password Generator!")
            break


if __name__ == "__main__":
    main()
