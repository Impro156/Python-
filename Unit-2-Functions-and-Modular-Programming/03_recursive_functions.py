"""Q3. Factorial and Fibonacci series using recursion."""
def factorial(n):
    if n < 0: raise ValueError("Factorial is not defined for negative integers.")
    if n in (0, 1): return 1
    return n * factorial(n - 1)

def fibonacci(n):
    if n <= 0: return []
    if n == 1: return [0]
    previous = fibonacci(n - 1)
    return previous + [previous[-1] + (previous[-2] if len(previous) > 1 else 1)]

number = int(input("Enter a non-negative integer for factorial: "))
terms = int(input("Enter number of Fibonacci terms: "))
print("Factorial:", factorial(number))
print("Fibonacci:", fibonacci(terms))
