"""Q18. Sum and product of digits using a while loop."""
number = abs(int(input("Enter an integer: ")))
if number == 0:
    digit_sum, digit_product = 0, 0
else:
    digit_sum, digit_product = 0, 1
    while number > 0:
        digit = number % 10
        digit_sum += digit
        digit_product *= digit
        number //= 10
print(f"Sum of digits: {digit_sum}")
print(f"Product of digits: {digit_product}")
