"""Q29. Menu-driven mathematical application."""
import math

def is_prime(n):
    if n < 2: return False
    for d in range(2, int(math.sqrt(n)) + 1):
        if n % d == 0: return False
    return True

def is_palindrome(n):
    return n >= 0 and str(n) == str(n)[::-1]

def is_armstrong(n):
    if n < 0: return False
    digits = str(n)
    return sum(int(d) ** len(digits) for d in digits) == n

while True:
    print("\n1. Prime  2. Palindrome  3. Armstrong")
    print("4. Factorial  5. Fibonacci series  6. Exit")
    choice = input("Choose an option: ")
    if choice == "6":
        print("Exiting application.")
        break
    if choice in {"1", "2", "3", "4"}:
        n = int(input("Enter a non-negative integer: "))
        if choice == "1":
            print("Prime" if is_prime(n) else "Not prime")
        elif choice == "2":
            print("Palindrome" if is_palindrome(n) else "Not palindrome")
        elif choice == "3":
            print("Armstrong" if is_armstrong(n) else "Not Armstrong")
        elif choice == "4":
            print(f"Factorial: {math.factorial(n)}" if n >= 0 else "Factorial needs n >= 0")
    elif choice == "5":
        terms = int(input("Enter number of terms: "))
        if terms < 0:
            print("Terms cannot be negative.")
        else:
            a, b = 0, 1
            series = []
            for _ in range(terms):
                series.append(a)
                a, b = b, a + b
            print("Fibonacci:", *series)
    else:
        print("Invalid option. Choose 1 to 6.")
