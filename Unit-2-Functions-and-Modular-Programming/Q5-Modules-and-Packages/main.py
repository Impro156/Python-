"""Q5. Import and use a user-defined module and package."""
import arithmetic  # Import the complete module.
from arithmetic import add, divide  # Import selected functions.
from student import display_details, calculate_result

print("Module add:", arithmetic.add(12, 4))
print("Selected import add:", add(12, 4))
print("Subtraction:", arithmetic.subtract(12, 4))
print("Multiplication:", arithmetic.multiply(12, 4))
print("Division:", divide(12, 4))

display_details("Aarav", "101", "MCA")
total, average, highest = calculate_result([78, 85, 92])
print(f"Total: {total}, Average: {average:.2f}, Highest: {highest}")
