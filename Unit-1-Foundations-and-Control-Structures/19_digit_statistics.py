"""Q19. Count, largest and smallest digit using a while loop."""
number = abs(int(input("Enter an integer: ")))
if number == 0:
    count, largest, smallest = 1, 0, 0
else:
    count, largest, smallest = 0, 0, 9
    while number > 0:
        digit = number % 10
        count += 1
        largest = max(largest, digit)
        smallest = min(smallest, digit)
        number //= 10
print(f"Number of digits: {count}")
print(f"Largest digit: {largest}")
print(f"Smallest digit: {smallest}")
