"""Q4. Demonstrate math, random and datetime standard libraries."""
import math
import random
from datetime import date, datetime

number = float(input("Enter a non-negative number for math functions: "))
if number < 0:
    print("Square root and factorial require a non-negative value.")
else:
    print("Square root:", math.sqrt(number))
    if number.is_integer():
        print("Factorial:", math.factorial(int(number)))
    else:
        print("Factorial: enter a whole number to calculate factorial.")
    print("Power (number ** 2):", math.pow(number, 2))
    print("Ceiling:", math.ceil(number))
    print("Floor:", math.floor(number))

values = [10, 20, 30, 40, 50]
print("\nRandom integer (1-100):", random.randint(1, 100))
print("Random list element:", random.choice(values))
random.shuffle(values)
print("Shuffled list:", values)

now = datetime.now()
print("\nCurrent date and time:", now.strftime("%Y-%m-%d %H:%M:%S"))
print("Day:", now.day, "Month:", now.month, "Year:", now.year)
first = date.fromisoformat(input("Enter first date (YYYY-MM-DD): "))
second = date.fromisoformat(input("Enter second date (YYYY-MM-DD): "))
print("Difference in days:", abs((second - first).days))
