"""Q10. Classify an integer by sign and parity."""
number = int(input("Enter an integer: "))
if number == 0:
    print("The number is zero.")
else:
    print("The number is positive." if number > 0 else "The number is negative.")
    print("The number is even." if number % 2 == 0 else "The number is odd.")
