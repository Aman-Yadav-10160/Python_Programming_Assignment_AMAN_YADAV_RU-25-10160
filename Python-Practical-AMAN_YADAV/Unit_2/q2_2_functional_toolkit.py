# Unit: 2
# Question: 2.2 - Functional Data Pipeline & Recursive Toolkit

operations = 0  # global counter


def count_operation():
    global operations
    operations += 1


def factorial(n):
    return 1 if n <= 1 else n * factorial(n - 1)


def fibonacci(n):
    return n if n < 2 else fibonacci(n - 1) + fibonacci(n - 2)


def recursive_sum(items):
    return 0 if not items else items[0] + recursive_sum(items[1:])


def binary_search(items, target, low=0, high=None):
    if high is None:
        high = len(items) - 1
    if low > high:
        return -1
    mid = (low + high) // 2
    if items[mid] == target:
        return mid
    if items[mid] < target:
        return binary_search(items, target, mid + 1, high)
    return binary_search(items, target, low, mid - 1)


def greet(name="Student", message="Welcome"):
    """Shows default and keyword arguments."""
    return f"{message}, {name}!"


def scope_demo():
    operations = 100  # local variable, does not change the global one
    return operations


def read_int(prompt, low, high):
    while True:
        try:
            value = int(input(prompt))
            if low <= value <= high:
                return value
        except ValueError:
            pass
        print(f"Enter a whole number from {low} to {high}.")


def read_list():
    while True:
        try:
            values = [int(x) for x in input("Integers separated by spaces: ").split()]
            if 0 < len(values) <= 500:
                return values
        except ValueError:
            pass
        print("Enter 1 to 500 integers.")


while True:
    print("\n1. Factorial  2. Fibonacci  3. List sum & binary search")
    print("4. Arguments & scope demo  5. Data pipeline  0. Exit")
    choice = input("Choice: ").strip()

    if choice == "0":
        print("Total operations:", operations)
        break
    elif choice == "1":
        n = read_int("n (0-500): ", 0, 500)
        print("Factorial:", factorial(n))
    elif choice == "2":
        n = read_int("How many terms (1-30): ", 1, 30)
        print("Series:", [fibonacci(i) for i in range(n)])
    elif choice == "3":
        values = read_list()
        print("Sum:", recursive_sum(values))
        ordered = sorted(values)
        target = read_int("Value to search: ", -10**12, 10**12)
        print("Sorted list:", ordered)
        print("Index in sorted list (-1 = not found):", binary_search(ordered, target))
    elif choice == "4":
        print(greet())
        print(greet(message="Hello", name="Python"))
        print("Local 'operations' inside function:", scope_demo())
        print("Global 'operations' before counting this:", operations)
    elif choice == "5":
        values = read_list()
        cleaned = list(filter(lambda x: x >= 0, values))
        evens = list(filter(lambda x: x % 2 == 0, cleaned))
        squared = list(map(lambda x: x ** 2, evens))
        discounted = list(map(lambda x: round(x * 0.9, 2), cleaned))
        print("Without negatives:", cleaned)
        print("Evens:", evens)
        print("Squared evens:", squared)
        print("After 10% discount:", discounted)
    else:
        print("Invalid choice.")
        continue

    count_operation()
    print("Operations so far:", operations)
