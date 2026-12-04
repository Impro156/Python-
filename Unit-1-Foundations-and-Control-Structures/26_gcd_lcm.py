"""Q26. Calculate GCD and LCM iteratively."""
a = int(input("Enter first positive integer: "))
b = int(input("Enter second positive integer: "))
if a <= 0 or b <= 0:
    print("Both numbers must be positive.")
else:
    x, y = a, b
    while y:
        x, y = y, x % y
    gcd = x
    lcm = (a * b) // gcd
    print(f"GCD: {gcd}")
    print(f"LCM: {lcm}")
