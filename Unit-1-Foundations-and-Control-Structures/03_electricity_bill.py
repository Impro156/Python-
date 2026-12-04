"""Q3. Electricity bill using progressive slabs.
Illustrative rates: first 100 units ₹1.50/unit, next 100 ₹2.50,
next 100 ₹4.00, units above 300 ₹6.00. Fixed charge ₹50."""
units = int(input("Enter electricity units consumed: "))
if units < 0:
    print("Units cannot be negative.")
else:
    remaining = units
    bill = 0.0
    slabs = [(100, 1.50), (100, 2.50), (100, 4.00), (float("inf"), 6.00)]
    for limit, rate in slabs:
        consumed = min(remaining, limit)
        bill += consumed * rate
        remaining -= consumed
        if remaining == 0:
            break
    fixed_charge = 50
    print(f"Energy charge: ₹{bill:.2f}")
    print(f"Fixed charge: ₹{fixed_charge:.2f}")
    print(f"Total electricity bill: ₹{bill + fixed_charge:.2f}")
