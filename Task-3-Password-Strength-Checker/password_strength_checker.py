import re

def check_password_strength(password):
    length_criteria = len(password) >= 8
    lowercase_criteria = re.search(r"[a-z]", password) is not None
    uppercase_criteria = re.search(r"[A-Z]", password) is not None
    digit_criteria = re.search(r"\d", password) is not None
    special_char_criteria = re.search(r"[!@#$%^&*(),.?\":{}|<>]", password) is not None

    score = sum([
        length_criteria,
        lowercase_criteria,
        uppercase_criteria,
        digit_criteria,
        special_char_criteria
    ])

    if score == 5:
        strength = "Very Strong 💪"
    elif score == 4:
        strength = "Strong 🔐"
    elif score == 3:
        strength = "Medium ⚠️"
    else:
        strength = "Weak ❌"

    print("\n========== Password Strength Report ==========")
    print(f"✔ Minimum Length (8+):      {'Yes' if length_criteria else 'No'}")
    print(f"✔ Lowercase Letter:         {'Yes' if lowercase_criteria else 'No'}")
    print(f"✔ Uppercase Letter:         {'Yes' if uppercase_criteria else 'No'}")
    print(f"✔ Numeric Digit:            {'Yes' if digit_criteria else 'No'}")
    print(f"✔ Special Character:        {'Yes' if special_char_criteria else 'No'}")

    print("\n----------------------------------------------")
    print(f"Overall Password Strength: {strength}")
    print("----------------------------------------------")


if __name__ == "__main__":
    print("=== Password Strength Checker ===")

    password = input("Enter a password to evaluate: ").strip()

    check_password_strength(password)