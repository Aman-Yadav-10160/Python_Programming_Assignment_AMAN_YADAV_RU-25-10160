# Unit: 1
# Question: 1.1 - Menu-Driven Number Theory & Pattern Suite

def read_int(prompt, minimum=1):
    """Keep asking until the user enters an integer >= minimum."""
    while True:
        try:
            value = int(input(prompt))  # explicit type casting
        except ValueError:
            print("Please enter a whole number.")
            continue
        if value < minimum:
            print(f"Number must be at least {minimum}.")
            continue
        return value


def prime_factors(n):
    factors = []
    divisor = 2
    while divisor * divisor <= n:
        while n % divisor == 0:
            factors.append(divisor)
            n //= divisor
        divisor += 1
    if n > 1:
        factors.append(n)
    return factors


def is_armstrong(n):
    digits = str(n)
    total = 0
    for d in digits:
        total += int(d) ** len(digits)
    return total == n


def gcd(a, b):
    while b:
        a, b = b, a % b
    return a


def pyramid(rows):
    for i in range(1, rows + 1):
        print(" " * (rows - i) * 2, end="")
        for j in range(1, i + 1):
            print(j, end=" ")
        for j in range(i - 1, 0, -1):
            print(j, end=" ")
        print()


while True:
    print("\n1. Prime factors & prime check")
    print("2. Armstrong & palindrome check")
    print("3. GCD and LCM")
    print("4. Number pyramid")
    print("5. Future option")
    print("0. Exit")
    choice = input("Enter choice: ").strip()

    if choice == "0":
        print("Goodbye!")
        break
    elif choice == "1":
        n = read_int("Enter a number (>= 2): ", 2)
        factors = prime_factors(n)
        print("Prime factors:", factors)
        print(n, "is prime" if len(factors) == 1 else "is not prime")
    elif choice == "2":
        n = read_int("Enter a number (>= 0): ", 0)
        print("Armstrong:", "Yes" if is_armstrong(n) else "No")
        print("Palindrome:", "Yes" if str(n) == str(n)[::-1] else "No")
    elif choice == "3":
        a = read_int("First number: ")
        b = read_int("Second number: ")
        g = gcd(a, b)
        print("GCD:", g)
        print("LCM:", a * b // g)
    elif choice == "4":
        pyramid(read_int("Number of rows: "))
    elif choice == "5":
        pass  # placeholder for a future option
    else:
        print("Invalid choice, try again.")
        continue
