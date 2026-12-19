# Name: Your Name | Roll No: 001 | Unit: 1 | Question: 1.1
# Menu-Driven Number Theory & Pattern Suite
#Aman kumar 
#ERP RU-25-10152

def get_positive_int(prompt):
    """Keep asking until the user enters a valid positive integer."""
    while True:
        raw = input(prompt)
        try:
            value = int(raw)            # explicit type casting
        except ValueError:
            print("Invalid input! Please enter a whole number.")
            continue
        if value <= 0:
            print("Number must be positive.")
            continue
        return value




def prime_factors(n):
    factors = []
    d = 2
    while d * d <= n:
        while n % d == 0:
            factors.append(d)
            n //= d
        d += 1
    if n > 1:
        factors.append(n)
    return factors


def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True


def is_armstrong(n):
    digits = str(n)
    power = len(digits)
    return sum(int(d) ** power for d in digits) == n


def is_palindrome(n):
    s = str(n)
    return s == s[::-1]


def gcd_lcm(a, b):
    x, y = a, b
    while y:
        x, y = y, x % y             # Euclid's algorithm using % operator
    gcd = x
    lcm = (a * b) // gcd
    return gcd, lcm


def pyramid(rows):
    for i in range(1, rows + 1):
        for _ in range(rows - i):
            print(" ", end="")
        for k in range(1, i + 1):
            print(k, end=" ")
        print()


def main():
    while True:
        print("\n===== NUMBER THEORY & PATTERN SUITE =====")
        print("1. Prime factors & prime check")
        print("2. Armstrong & palindrome check")
        print("3. GCD & LCM")
        print("4. Numeric pyramid")
        print("5. (Reserved for future option)")
        print("0. Exit")
        choice = input("Enter your choice: ").strip()

        if choice == "0":
            print("Goodbye!")
            break
        elif choice == "1":
            n = get_positive_int("Enter a number: ")
            print("Prime factors:", prime_factors(n))
            print("Is prime?", "Yes" if is_prime(n) else "No")
        elif choice == "2":
            n = get_positive_int("Enter a number: ")
            print("Armstrong?", "Yes" if is_armstrong(n) else "No")
            print("Palindrome?", "Yes" if is_palindrome(n) else "No")
        elif choice == "3":
            a = get_positive_int("Enter first number: ")
            b = get_positive_int("Enter second number: ")
            g, l = gcd_lcm(a, b)
            print(f"GCD = {g}, LCM = {l}")
        elif choice == "4":
            rows = get_positive_int("Enter number of rows: ")
            pyramid(rows)
        elif choice == "5":
            pass                        # placeholder for a future option
        else:
            print("Invalid choice! Try again.")
            continue                    # re-prompt the menu


if __name__ == "__main__":
    main()
