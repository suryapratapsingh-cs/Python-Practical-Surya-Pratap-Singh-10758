# Name: Surya Pratap Singh
# Roll No: RU_25-10758
# Unit: 1
# Question No: 1.1
# Title: Menu-Driven Number Theory & Pattern Suite


def read_int(prompt):
    """Read an integer with explicit type casting and validation."""
    try:
        return int(input(prompt))          # explicit str -> int casting
    except ValueError:
        print("  Invalid input! Please enter a whole number.")
        return None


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
    return n == sum(int(d) ** power for d in digits)


def is_palindrome(n):
    return str(n) == str(n)[::-1]


def gcd(a, b):
    while b != 0:
        a, b = b, a % b
    return a


def print_pyramid(rows):
    for i in range(1, rows + 1):
        print(" " * (rows - i), end="")
        for j in range(1, i + 1):
            print(j, end=" ")
        print()


while True:
    print("\n===== NUMBER THEORY & PATTERN SUITE =====")
    print("1. Prime factors & prime check")
    print("2. Armstrong & Palindrome check")
    print("3. GCD & LCM")
    print("4. Numeric pyramid pattern")
    print("5. Future option (coming soon)")
    print("0. Exit")
    choice = input("Enter your choice: ").strip()

    if choice not in ("0", "1", "2", "3", "4", "5"):
        print("  Invalid choice! Try again.")
        continue                            # re-prompt on invalid choice

    if choice == "0":
        print("Thank you! Exiting...")
        break                               # exit the program

    elif choice == "1":
        n = read_int("Enter a number (>= 2): ")
        if n is None or n < 2:
            print("  Please enter an integer >= 2.")
            continue
        factors = prime_factors(n)
        print(f"Prime factors of {n}: {factors}")
        print(f"{n} is {'a PRIME' if len(factors) == 1 else 'NOT a prime'} number.")

    elif choice == "2":
        n = read_int("Enter a non-negative number: ")
        if n is None or n < 0:
            print("  Please enter a non-negative integer.")
            continue
        print(f"{n} is {'an' if is_armstrong(n) else 'NOT an'} Armstrong number.")
        print(f"{n} is {'a' if is_palindrome(n) else 'NOT a'} Palindrome.")

    elif choice == "3":
        a = read_int("Enter first number: ")
        b = read_int("Enter second number: ")
        if a is None or b is None or a <= 0 or b <= 0:
            print("  Please enter two positive integers.")
            continue
        g = gcd(a, b)
        print(f"GCD({a}, {b}) = {g}")
        print(f"LCM({a}, {b}) = {a * b // g}")

    elif choice == "4":
        rows = read_int("Enter number of rows: ")
        if rows is None or rows <= 0:
            print("  Please enter a positive integer.")
            continue
        print_pyramid(rows)

    elif choice == "5":
        pass                                # placeholder for a future option
        print("This feature is coming soon!")
