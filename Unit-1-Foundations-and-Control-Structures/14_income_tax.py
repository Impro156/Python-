"""Q14. Annual income tax using illustrative progressive slabs.
Assumptions: 0% up to ₹3,00,000; 5% on next ₹3,00,000;
10% on next ₹4,00,000; 15% above ₹10,00,000.
This is an academic example, not current tax advice."""
income = float(input("Enter annual income: ₹"))
if income < 0:
    print("Income cannot be negative.")
else:
    remaining = income
    tax = 0.0
    for slab, rate in [(300000, 0.00), (300000, 0.05),
                       (400000, 0.10), (float("inf"), 0.15)]:
        taxable = min(remaining, slab)
        tax += taxable * rate
        remaining -= taxable
        if remaining <= 0:
            break
    print(f"Annual income: ₹{income:.2f}")
    print(f"Tax payable: ₹{tax:.2f}")
    print(f"Income after this illustrative tax: ₹{income-tax:.2f}")
