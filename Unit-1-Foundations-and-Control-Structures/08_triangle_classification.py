"""Q8. Validate and classify a triangle."""
a, b, c = [float(input(f"Enter side {i}: ")) for i in ("A", "B", "C")]
if min(a, b, c) <= 0 or a + b <= c or a + c <= b or b + c <= a:
    print("The sides do not form a valid triangle.")
elif a == b == c:
    print("Equilateral triangle")
elif a == b or b == c or a == c:
    print("Isosceles triangle")
else:
    print("Scalene triangle")
