"""Q17. Check an integer palindrome using a while loop."""
number = int(input("Enter a non-negative integer: "))
if number < 0:
    print("Negative numbers are not considered palindromes here.")
else:
    original = number
    n = number
    reverse = 0
    while n > 0:
        reverse = reverse * 10 + n % 10
        n //= 10
    print("Palindrome" if original == reverse else "Not a palindrome")
