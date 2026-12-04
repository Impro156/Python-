"""Q23. Display prime numbers in an inclusive range and count them."""
start = int(input("Enter range start: "))
end = int(input("Enter range end: "))
if start > end:
    start, end = end, start
primes = []
for number in range(max(2, start), end + 1):
    prime = True
    for divisor in range(2, int(number ** 0.5) + 1):
        if number % divisor == 0:
            prime = False
            break
    if prime:
        primes.append(number)
print("Prime numbers:", primes)
print("Total prime numbers:", len(primes))
