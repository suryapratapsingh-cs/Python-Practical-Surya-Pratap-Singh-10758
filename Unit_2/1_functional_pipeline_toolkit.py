# Name: Surya Pratap Singh
# Roll No: RU_25-10758
# Unit: 2
# Question No: 2.2
# Title: Functional Data Pipeline & Recursive Toolkit

operation_count = 0          # global variable tracking total operations executed


def track():
    global operation_count
    operation_count += 1


# ---------- (a) Recursive functions ----------
def factorial(n):
    track()
    return 1 if n <= 1 else n * factorial(n - 1)


def fibonacci(n):
    track()
    return n if n < 2 else fibonacci(n - 1) + fibonacci(n - 2)


def list_sum(lst):
    track()
    return 0 if not lst else lst[0] + list_sum(lst[1:])


def binary_search(lst, target, low=0, high=None):
    track()
    if high is None:
        high = len(lst) - 1
    if low > high:
        return -1
    mid = (low + high) // 2
    if lst[mid] == target:
        return mid
    if lst[mid] < target:
        return binary_search(lst, target, mid + 1, high)
    return binary_search(lst, target, low, mid - 1)


# ---------- (b) Arguments & scope ----------
def greet(name, greeting="Hello", punctuation="!"):
    track()
    return f"{greeting}, {name}{punctuation}"


def scope_demo():
    track()
    local_counter = 0                     # local variable
    local_counter += 1
    print(f"  Local counter (inside function)  : {local_counter}")
    print(f"  Global operation_count (so far)  : {operation_count}")


# ---------- (c) Lambda / filter / map pipeline ----------
def pipeline(numbers):
    track()
    non_negative = list(filter(lambda x: x >= 0, numbers))
    evens = list(filter(lambda x: x % 2 == 0, non_negative))
    discounted = list(map(lambda x: round(x * 0.90, 2), non_negative))   # 10% discount
    squared = list(map(lambda x: x ** 2, evens))
    print(f"  Original list          : {numbers}")
    print(f"  After removing negatives: {non_negative}")
    print(f"  Even numbers           : {evens}")
    print(f"  10% discounted values  : {discounted}")
    print(f"  Squares of evens       : {squared}")


def read_list(prompt):
    try:
        return [int(x) for x in input(prompt).replace(",", " ").split()]
    except ValueError:
        print("  Invalid list! Enter only integers.")
        return None


while True:
    print("\n===== FUNCTIONAL & RECURSIVE TOOLKIT =====")
    print("1. Recursion (Fibonacci / Factorial / List sum / Binary search)")
    print("2. Default args, keyword args & scope")
    print("3. Lambda + filter + map data pipeline")
    print("0. Exit")
    ch = input("Enter choice: ").strip()

    if ch == "1":
        try:
            n = int(input("Enter n (0-20) for Fibonacci & Factorial: "))
            if not 0 <= n <= 20:
                raise ValueError
        except ValueError:
            print("  Enter an integer between 0 and 20.")
            continue
        print(f"  Fibonacci series : {[fibonacci(i) for i in range(n + 1)]}")
        print(f"  Factorial({n})    : {factorial(n)}")
        nums = read_list("Enter numbers (space/comma separated): ")
        if nums:
            print(f"  Recursive sum    : {list_sum(nums)}")
            nums.sort()
            try:
                target = int(input("Enter number to binary-search: "))
                pos = binary_search(nums, target)
                print(f"  Sorted list: {nums}")
                print(f"  Found at index {pos}" if pos != -1 else "  Not found in list")
            except ValueError:
                print("  Invalid target.")
    elif ch == "2":
        print(" ", greet("Surya"))
        print(" ", greet("Surya", "Namaste"))
        print(" ", greet(punctuation=".", name="Surya", greeting="Good morning"))
        scope_demo()
    elif ch == "3":
        nums = read_list("Enter numbers (can include negatives): ")
        if nums:
            pipeline(nums)
    elif ch == "0":
        print(f"Total operations executed: {operation_count}. Goodbye!")
        break
    else:
        print("  Invalid choice!")
