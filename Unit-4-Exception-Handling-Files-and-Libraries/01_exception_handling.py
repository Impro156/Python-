"""Q1. Demonstrate common exceptions, else, finally and raise."""
try:
    numerator = float(input("Numerator: "))
    denominator = float(input("Denominator: "))
    print("Division result:", numerator / denominator)
    values = [10, 20, 30]
    index = int(input("Enter list index (0-2): "))
    print("List value:", values[index])
    age = int(input("Enter age: "))
    if age < 18:
        raise ValueError("Age must be 18 or above.")
except ZeroDivisionError:
    print("Error: division by zero is not allowed.")
except ValueError as error:
    print("Invalid value:", error)
except IndexError:
    print("Error: list index is outside the valid range.")
else:
    print("All operations completed without an exception.")
finally:
    print("Finally block: this message always executes.")
