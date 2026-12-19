# Unit: 2 | Question: 2.3
# Fault-tolerant scientific calculator and logger

import math

class NegativeSqrtError(Exception):
    """Raised when square root of a negative number is requested."""

history = []

def calculate(choice, x, y=None):
    if choice == "1":
        if y == 0:
            raise ZeroDivisionError("Cannot divide by zero.")
        return x / y
    if choice == "2":
        return x + y
    if choice == "3":
        return x - y
    if choice == "4":
        return x * y
    if choice == "5":
        return x ** y
    if choice == "6":
        if x < 0:
            raise NegativeSqrtError("Square root requires a non-negative number.")
        return math.sqrt(x)
    if choice == "7":
        if x <= 0:
            raise ValueError("Logarithm input must be greater than zero.")
        return math.log(x)
    if choice == "8":
        return math.sin(math.radians(x))
    if choice == "9":
        return math.cos(math.radians(x))
    if choice == "10":
        return math.tan(math.radians(x))
    raise ValueError("Unknown operation.")

while True:
    print("\\n1 Divide 2 Add 3 Subtract 4 Multiply 5 Power")
    print("6 Square root 7 Natural log 8 Sin 9 Cos 10 Tan")
    print("11 Show history 0 Exit")
    choice = input("Choose operation: ").strip()

    if choice == "0":
        print("Calculator closed.")
        break
    if choice == "11":
        print("Valid calculation history:")
        for item in history:
            print(item)
        continue

    try:
        if choice in {"1", "2", "3", "4", "5"}:
            x = float(input("First number: "))
            y = float(input("Second number: "))
            result = calculate(choice, x, y)
        elif choice in {"6", "7", "8", "9", "10"}:
            x = float(input("Enter number: "))
            result = calculate(choice, x)
        else:
            raise ValueError("Please select a valid menu option.")

        if not math.isfinite(result):
            raise OverflowError("Result is too large or not finite.")
        record = f"Operation {choice}: result = {result}"
        history.append(record)
        print("Result:", result)

    except (ValueError, ZeroDivisionError, OverflowError, NegativeSqrtError) as error:
        print("Calculation error:", error)
    else:
        print("Calculation completed successfully.")
    finally:
        print("Audit status: calculation attempt recorded.")
