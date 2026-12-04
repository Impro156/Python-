"""Q16. Reverse the digits of an integer using a while loop."""
number = int(input("Enter an integer: "))
sign = -1 if number < 0 else 1
n = abs(number)
reversed_number = 0
while n > 0:
    digit = n % 10
    reversed_number = reversed_number * 10 + digit
    n //= 10
print(f"Reversed number: {sign * reversed_number}")
