# Name: Surya Pratap Singh
# Roll No: RU_25-10758
# Unit: 1
# Question No: 1.2
# Title: Text Forensics & Password Policy Auditor

import re
import string

paragraph = input("Enter a multi-word paragraph: ")
password = input("Enter a candidate password: ")
email = input("Enter an email (for masking demo): ").strip()
phone = input("Enter a phone number (for masking demo): ").strip()

# ---------- Text report ----------
words = paragraph.split()
sentences = [s for s in re.split(r"[.!?]+", paragraph) if s.strip()]

upper = lower = digits = special = spaces = 0
for ch in paragraph:
    if ch.isupper():
        upper += 1
    elif ch.islower():
        lower += 1
    elif ch.isdigit():
        digits += 1
    elif ch.isspace():
        spaces += 1
    else:
        special += 1

palindromes = []
for w in words:
    clean = w.strip(string.punctuation).lower()
    if len(clean) > 1 and clean == clean[::-1]:
        palindromes.append(clean)

reversed_words = [w[::-1] for w in words]


def mask_email(e):
    if "@" not in e:
        return "Invalid email"
    local, domain = e.split("@", 1)
    if len(local) <= 2:
        return local[0] + "*" * (len(local) - 1) + "@" + domain
    return local[0] + "*" * (len(local) - 2) + local[-1] + "@" + domain


def mask_phone(p):
    return "*" * (len(p) - 4) + p[-4:] if len(p) > 4 else p


print("\n========== TEXT FORENSICS REPORT ==========")
print(f"Word count      : {len(words)}")
print(f"Sentence count  : {len(sentences)}")
print("--- Character breakdown ---")
print(f"Uppercase       : {upper}")
print(f"Lowercase       : {lower}")
print(f"Digits          : {digits}")
print(f"Special symbols : {special}")
print(f"Spaces          : {spaces}")
print(f"Palindrome words: {palindromes if palindromes else 'None'}")
print(f"Reversed words  : {' '.join(reversed_words)}")
print(f"Masked email    : {mask_email(email)}")
print(f"Masked phone    : {mask_phone(phone)}")

# ---------- Password audit ----------
rules = {
    "Length >= 10": len(password) >= 10,
    "Has uppercase AND lowercase": any(c.isupper() for c in password) and any(c.islower() for c in password),
    "Has a digit": any(c.isdigit() for c in password),
    "Has a symbol": any(c in string.punctuation for c in password),
    "Has no spaces": " " not in password,
}
score = sum(rules.values())

print("\n========== PASSWORD AUDIT ==========")
for rule, passed in rules.items():
    print(f"[{'PASS' if passed else 'FAIL'}] {rule}")
print(f"Strength score: {score}/5", end="  ->  ")
if score == 5:
    print("STRONG")
elif score >= 3:
    print("MEDIUM")
else:
    print("WEAK")
