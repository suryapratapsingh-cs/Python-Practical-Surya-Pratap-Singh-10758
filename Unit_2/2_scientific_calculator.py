# Name: Surya Pratap Singh
# Roll No: RU_25-10758
# Unit: 2
# Question No: 2.3
# Title: Fault-Tolerant Scientific Calculator & Logger

import math


class NegativeSqrtError(Exception):
    """Raised when square root of a negative number is requested."""


history = []        # in-memory list of valid calculations
attempts = 0

MENU = """
===== SCIENTIFIC CALCULATOR =====
 1. Add          2. Subtract     3. Multiply     4. Divide
 5. Power        6. Square root  7. Logarithm (natural)
 8. sin (deg)    9. cos (deg)   10. tan (deg)
11. Show history                 0. Exit"""

TWO_INPUT = {"1": "+", "2": "-", "3": "*", "4": "/", "5": "^"}
ONE_INPUT = {"6": "sqrt", "7": "log", "8": "sin", "9": "cos", "10": "tan"}


def compute(op, a, b=None):
    if op == "+":
        return a + b
    if op == "-":
        return a - b
    if op == "*":
        return a * b
    if op == "/":
        return a / b                        # may raise ZeroDivisionError
    if op == "^":
        return math.pow(a, b)               # may raise OverflowError / ValueError
    if op == "sqrt":
        if a < 0:
            raise NegativeSqrtError("Cannot take square root of a negative number")
        return math.sqrt(a)
    if op == "log":
        return math.log(a)                  # ValueError if a <= 0
    if op == "sin":
        return math.sin(math.radians(a))
    if op == "cos":
        return math.cos(math.radians(a))
    if op == "tan":
        return math.tan(math.radians(a))


while True:
    print(MENU)
    ch = input("Enter choice: ").strip()
    if ch == "0":
        print("Calculator closed. Goodbye!")
        break
    if ch == "11":
        if not history:
            print("  No history yet.")
        for i, h in enumerate(history, 1):
            print(f"  {i}. {h}")
        continue
    if ch not in TWO_INPUT and ch not in ONE_INPUT:
        print("  Invalid choice!")
        continue

    attempts += 1
    try:
        if ch in TWO_INPUT:
            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))
            op = TWO_INPUT[ch]
            result = compute(op, a, b)
            record = f"{a} {op} {b} = {result}"
        else:
            a = float(input("Enter number: "))
            op = ONE_INPUT[ch]
            result = compute(op, a)
            record = f"{op}({a}) = {result}"
    except ValueError as e:
        print(f"  ValueError: invalid input or math domain error ({e})")
    except ZeroDivisionError:
        print("  ZeroDivisionError: division by zero is not allowed")
    except OverflowError:
        print("  OverflowError: result is too large to compute")
    except NegativeSqrtError as e:
        print(f"  NegativeSqrtError: {e}")
    else:
        print(f"  Result: {record}")
        history.append(record)
    finally:
        print(f"  [Audit] Attempts: {attempts} | Valid: {len(history)} | Failed: {attempts - len(history)}")
