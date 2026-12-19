# Name: Your Name | Roll No: 001 | Unit: 1 | Question: 1.2
# Text Forensics & Password Policy Auditor
# Aman kumar
#ERP RU-25-10152

import re


def analyze_paragraph(text):
    print("\n----- TEXT REPORT -----")
    words = text.split()
    sentences = [s for s in re.split(r"[.!?]+", text) if s.strip()]
    print("Word count     :", len(words))
    print("Sentence count :", len(sentences))

    upper = lower = digits = spaces = special = 0
    for ch in text:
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
    print(f"Uppercase: {upper} | Lowercase: {lower} | Digits: {digits} | "
          f"Special: {special} | Spaces: {spaces}")

    
    palindromes = []
    reversed_words = []
    for w in words:
        clean = w.strip(".,!?;:\"'()").lower()
        reversed_words.append(clean[::-1])
        if len(clean) > 1 and clean == clean[::-1] and clean not in palindromes:
            palindromes.append(clean)
    print("Palindrome words:", palindromes if palindromes else "None")
    print("Reversed words  :", " ".join(reversed_words))

    # Masking: emails -> e***@domain, long digit runs -> show last 4 only
    masked = re.sub(r"\b([A-Za-z0-9._%+-])[A-Za-z0-9._%+-]*@", r"\1***@", text)
    masked = re.sub(r"\d{6,}(\d{4})",
                    lambda m: "*" * (len(m.group(0)) - 4) + m.group(1), masked)
    print("Masked preview  :", masked[:100])   # string slicing


def check_password(pwd):
    print("\n----- PASSWORD AUDIT -----")
    rules = {
        "Length >= 10": len(pwd) >= 10,
        "Mixed case (upper & lower)": any(c.isupper() for c in pwd)
                                      and any(c.islower() for c in pwd),
        "Contains a digit": any(c.isdigit() for c in pwd),
        "Contains a symbol": any(not c.isalnum() and not c.isspace() for c in pwd),
        "No spaces": " " not in pwd,
    }
    for rule, ok in rules.items():
        print(f"  [{'PASS' if ok else 'FAIL'}] {rule}")
    print(f"Strength score: {sum(rules.values())}/5")


def main():
    paragraph = input("Enter a paragraph:\n")
    analyze_paragraph(paragraph)
    password = input("\nEnter a candidate password: ")
    check_password(password)


if __name__ == "__main__":
    main()
