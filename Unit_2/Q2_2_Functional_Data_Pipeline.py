# Unit: 2 | Question: 2.2
# Functional data pipeline and recursive toolkit

operation_count = 0

def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)

def recursive_sum(values):
    if not values:
        return 0
    return values[0] + recursive_sum(values[1:])

def recursive_binary_search(values, target, low=0, high=None):
    if high is None:
        high = len(values) - 1
    if low > high:
        return -1
    mid = (low + high) // 2
    if values[mid] == target:
        return mid
    if target < values[mid]:
        return recursive_binary_search(values, target, low, mid - 1)
    return recursive_binary_search(values, target, mid + 1, high)

def greet(name="Student"):
    global operation_count
    operation_count += 1
    return f"Hello, {name}!"

def show_details(name, course):
    global operation_count
    operation_count += 1
    print(f"Name: {name} | Course: {course}")

def data_pipeline(numbers):
    clean = list(filter(lambda x: x >= 0, numbers))
    evens = list(filter(lambda x: x % 2 == 0, clean))
    squared = list(map(lambda x: x ** 2, evens))
    discounted = list(map(lambda x: round(x * 0.90, 2), squared))
    return clean, evens, squared, discounted

while True:
    print("\\n1 Fibonacci  2 Factorial  3 Recursive sum")
    print("4 Binary search  5 Function arguments/scope")
    print("6 Data pipeline  0 Exit")
    choice = input("Choice: ").strip()

    try:
        if choice == "0":
            print("Total tracked function operations:", operation_count)
            break
        elif choice == "1":
            n = int(input("How many Fibonacci terms? "))
            if not 0 <= n <= 30:
                print("Enter a value from 0 to 30.")
                continue
            print([fibonacci(i) for i in range(n)])
        elif choice == "2":
            n = int(input("Enter n (0-900): "))
            if not 0 <= n <= 900:
                print("Enter a value from 0 to 900.")
                continue
            print("Factorial:", factorial(n))
        elif choice == "3":
            nums = list(map(int, input("Enter integers separated by spaces: ").split()))
            print("Recursive sum:", recursive_sum(nums))
        elif choice == "4":
            nums = sorted(map(int, input("Enter integers separated by spaces: ").split()))
            target = int(input("Target: "))
            print("Sorted list:", nums)
            print("Index:", recursive_binary_search(nums, target))
        elif choice == "5":
            print(greet())
            print(greet("Asha"))
            show_details(course="Python", name="Asha")  # keyword arguments
            print("Global operation count:", operation_count)
        elif choice == "6":
            nums = list(map(float, input("Enter numbers separated by spaces: ").split()))
            clean, evens, squared, discounted = data_pipeline(nums)
            print("Cleaned non-negative values:", clean)
            print("Even values:", evens)
            print("Squared values:", squared)
            print("After 10% discount:", discounted)
        else:
            print("Invalid choice.")
    except ValueError:
        print("Invalid input. Please enter numeric values where required.")
