"""Q27. Multiplication tables from 1 to 10 using nested for loops."""
for number in range(1, 11):
    print(f"Table of {number}")
    for multiplier in range(1, 11):
        print(f"{number:2} x {multiplier:2} = {number * multiplier:3}")
    print("-" * 20)
