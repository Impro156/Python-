"""Q7. Find largest and smallest of three numbers."""
numbers = [float(input(f"Enter number {i}: ")) for i in range(1, 4)]
largest = smallest = numbers[0]
for number in numbers[1:]:
    if number > largest:
        largest = number
    if number < smallest:
        smallest = number
print(f"Largest: {largest:g}")
print(f"Smallest: {smallest:g}")
