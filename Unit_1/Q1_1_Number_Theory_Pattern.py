# Unit: 1 | Question: 1.1
# Menu-driven number theory and pattern suite

import math

def prime_check(n):
    if n < 2:
        return False
    for i in range(2, math.isqrt(n) + 1):
        if n % i == 0:
            return False
    return True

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

def is_armstrong(n):
    digits = str(n)
    power = len(digits)
    return sum(int(d) ** power for d in digits) == n

def is_palindrome(n):
    s = str(n)
    return s == s[::-1]

def numeric_pyramid(rows):
    for i in range(1, rows + 1):
        print(" " * (rows - i), end="")
        for j in range(1, i + 1):
            print(j, end=" ")
        print()

while True:
    print("\\n--- NUMBER THEORY MENU ---")
    print("1. Prime check and prime factors")
    print("2. Armstrong and palindrome check")
    print("3. GCD and LCM")
    print("4. Numeric pyramid")
    print("5. Future option (placeholder)")
    print("0. Exit")

    try:
        choice = int(input("Enter your choice: "))
    except ValueError:
        print("Please enter a valid integer choice.")
        continue

    if choice == 0:
        print("Program ended.")
        break
    elif choice == 1:
        try:
            n = int(input("Enter a positive integer: "))
            if n <= 0:
                print("Number must be positive.")
                continue
            print("Prime:", "Yes" if prime_check(n) else "No")
            print("Prime factors:", prime_factors(n))
        except ValueError:
            print("Invalid number.")
            continue
    elif choice == 2:
        try:
            n = int(input("Enter a non-negative integer: "))
            if n < 0:
                print("Enter a non-negative number.")
                continue
            print("Armstrong:", is_armstrong(n))
            print("Palindrome:", is_palindrome(n))
        except ValueError:
            print("Invalid number.")
            continue
    elif choice == 3:
        try:
            a = int(input("Enter first integer: "))
            b = int(input("Enter second integer: "))
            gcd = math.gcd(a, b)
            lcm = abs(a * b) // gcd if gcd else 0
            print("GCD:", gcd)
            print("LCM:", lcm)
        except ValueError:
            print("Invalid input.")
            continue
    elif choice == 4:
        try:
            rows = int(input("Enter number of rows (1-20): "))
            if not 1 <= rows <= 20:
                print("Rows must be between 1 and 20.")
                continue
            numeric_pyramid(rows)
        except ValueError:
            print("Invalid row count.")
            continue
    elif choice == 5:
        pass  # Placeholder for a future menu option
        print("This option will be added in a future version.")
    else:
        print("Invalid choice. Try again.")
        continue
