"""Q25. Display all factors and their count."""
number = int(input("Enter a positive integer: "))
if number <= 0:
    print("Enter a positive integer.")
else:
    factors = [i for i in range(1, number + 1) if number % i == 0]
    print("Factors:", factors)
    print("Total factors:", len(factors))
