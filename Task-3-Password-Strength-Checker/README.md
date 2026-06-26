# Task 3 - Password Strength Checker

## 📌 Objective

Develop a Python application to evaluate the strength of user passwords based on common cybersecurity standards. The program analyzes password complexity using multiple security criteria and classifies the password as Weak, Medium, Strong, or Very Strong.

---

## ✨ Features

- Checks minimum password length
- Detects lowercase letters
- Detects uppercase letters
- Detects numeric digits
- Detects special characters
- Generates a detailed password strength report
- Classifies password strength into four levels:
  - Weak
  - Medium
  - Strong
  - Very Strong

---

## 🛠️ Technologies Used

- Python
- Regular Expressions (`re`)

---

## 📂 Project Files

- `password_strength_checker.py` – Main Python program
- `Screenshot.png` – Program execution screenshot

---

## ▶️ How to Run

1. Run the program:

```bash
python password_strength_checker.py
```

2. Enter a password when prompted.

3. The program evaluates the password and displays a detailed strength report.

---

## 📸 Output

Example:

```
Enter a password to check its strength:
Hello@123

Password Strength Report:
✔ Length >= 8
✔ Contains lowercase
✔ Contains uppercase
✔ Contains number
✔ Contains special character

Overall Strength: Very Strong 💪
```

A sample execution is available in `Screenshot.png`.

---

## 📚 Learning Outcomes

- Password strength validation
- Regular Expressions in Python
- User input validation
- Basic cybersecurity concepts
- Secure password evaluation techniques