# Unit: 1 | Question: 1.2
# Text forensics and password policy auditor

import re
import string

paragraph = input("Enter a paragraph: ")
password = input("Enter a candidate password: ")

words = re.findall(r"\b[\w']+\b", paragraph)
sentences = [s for s in re.split(r"[.!?]+", paragraph) if s.strip()]

upper = sum(ch.isupper() for ch in paragraph)
lower = sum(ch.islower() for ch in paragraph)
digits = sum(ch.isdigit() for ch in paragraph)
spaces = sum(ch.isspace() for ch in paragraph)
special = sum(not ch.isalnum() and not ch.isspace() for ch in paragraph)

palindrome_words = [
    w for w in words
    if len(w) > 1 and w.lower() == w.lower()[::-1]
]

print("\\n--- TEXT FORENSICS REPORT ---")
print("Word count:", len(words))
print("Sentence count:", len(sentences))
print("Uppercase characters:", upper)
print("Lowercase characters:", lower)
print("Digits:", digits)
print("Special symbols:", special)
print("Spaces:", spaces)
print("Palindrome words:", palindrome_words or "None")
print("Reversed words:", [w[::-1] for w in words])

# Mask an email address and phone-like number in the paragraph.
masked = re.sub(
    r"([A-Za-z0-9._%+-])[A-Za-z0-9._%+-]*(@[A-Za-z0-9.-]+\.[A-Za-z]{2,})",
    r"\1***\2", paragraph
)
masked = re.sub(r"\b(\d{2})\d{5,}(\d{2})\b", r"\1*****\2", masked)
print("Masked preview:", masked[:250])

rules = {
    "At least 10 characters": len(password) >= 10,
    "Contains uppercase and lowercase": any(c.isupper() for c in password)
                                         and any(c.islower() for c in password),
    "Contains a digit": any(c.isdigit() for c in password),
    "Contains a symbol": any(c in string.punctuation for c in password),
    "Contains no spaces": not any(c.isspace() for c in password)
}

print("\\n--- PASSWORD AUDIT ---")
score = 0
for rule, passed in rules.items():
    print(f"{rule}: {'PASS' if passed else 'FAIL'}")
    score += int(passed)

print(f"Password strength score: {score}/5")
if score == 5:
    print("Strength: Strong")
elif score >= 3:
    print("Strength: Moderate")
else:
    print("Strength: Weak")
