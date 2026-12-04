"""Q1. Arithmetic functions; positional, keyword and default arguments."""
def calculate(a, b, operation="add"):
    if operation == "add": return a + b
    if operation == "subtract": return a - b
    if operation == "multiply": return a * b
    if operation == "divide":
        if b == 0: raise ZeroDivisionError("Cannot divide by zero.")
        return a / b
    raise ValueError("Choose add, subtract, multiply or divide.")

x = float(input("First number: "))
y = float(input("Second number: "))
print("Positional addition:", calculate(x, y))
print("Keyword subtraction:", calculate(a=x, b=y, operation="subtract"))
print("Keyword multiplication:", calculate(a=x, b=y, operation="multiply"))
try:
    print("Division:", calculate(x, y, operation="divide"))
except ZeroDivisionError as error:
    print(error)
