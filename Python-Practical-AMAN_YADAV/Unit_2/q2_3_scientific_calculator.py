# Unit: 2
# Question: 2.3 - Fault-Tolerant Scientific Calculator & Logger

import math


class NegativeSqrtError(Exception):
    """Raised for the square root of a negative number."""


history = []


def read_number(prompt):
    value = float(input(prompt))  # raises ValueError for bad input
    if not math.isfinite(value):
        raise ValueError("number must be finite")
    return value


def divide(a, b):
    return a / b  # raises ZeroDivisionError


def power(a, b):
    if a == 0 and b < 0:
        raise ZeroDivisionError("zero cannot have a negative power")
    return math.pow(a, b)  # raises OverflowError / ValueError


def square_root(a):
    if a < 0:
        raise NegativeSqrtError("cannot take the square root of a negative number")
    return math.sqrt(a)


def tangent(degrees):
    angle = math.radians(degrees)
    if math.isclose(math.cos(angle), 0, abs_tol=1e-12):
        raise ValueError("tan is undefined at this angle")
    return math.tan(angle)


# choice: (label, number of inputs, function)
OPERATIONS = {
    "1": ("add", 2, lambda a, b: a + b),
    "2": ("subtract", 2, lambda a, b: a - b),
    "3": ("multiply", 2, lambda a, b: a * b),
    "4": ("divide", 2, divide),
    "5": ("power", 2, power),
    "6": ("sqrt", 1, square_root),
    "7": ("natural log", 1, math.log),
    "8": ("sin (degrees)", 1, lambda a: math.sin(math.radians(a))),
    "9": ("cos (degrees)", 1, lambda a: math.cos(math.radians(a))),
    "10": ("tan (degrees)", 1, tangent),
}

while True:
    print()
    for key, (label, _, _) in OPERATIONS.items():
        print(f"{key}. {label}")
    print("h. history   0. exit")
    choice = input("Choice: ").strip().lower()

    if choice == "0":
        break
    if choice == "h":
        print("\n".join(history) if history else "No calculations yet.")
        continue
    if choice not in OPERATIONS:
        print("Invalid choice.")
        continue

    label, count, function = OPERATIONS[choice]
    status = "FAILED"
    try:
        numbers = [read_number(f"Number {i + 1}: ") for i in range(count)]
        result = function(*numbers)
        if not math.isfinite(result):
            raise OverflowError("result is too large")
    except NegativeSqrtError as error:
        print("Math error:", error)
    except ZeroDivisionError:
        print("Error: division by zero is not allowed.")
    except OverflowError:
        print("Error: the result is too large.")
    except ValueError as error:
        print("Invalid value:", error)
    else:
        status = "SUCCESS"
        entry = f"{label}{tuple(numbers)} = {result:.10g}"
        history.append(entry)
        print(entry)
    finally:
        print(f"[Audit] {label}: {status}")
