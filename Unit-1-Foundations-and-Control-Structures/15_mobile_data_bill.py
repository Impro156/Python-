"""Q15. Mobile data bill using illustrative usage slabs.
Assumptions: up to 1 GB ₹50; >1 to 3 GB ₹100; >3 to 5 GB ₹150;
above 5 GB ₹150 plus ₹30 for each additional GB (pro-rata)."""
usage = float(input("Enter monthly data usage in GB: "))
if usage < 0:
    print("Usage cannot be negative.")
elif usage <= 1:
    bill = 50
elif usage <= 3:
    bill = 100
elif usage <= 5:
    bill = 150
else:
    bill = 150 + (usage - 5) * 30
print(f"Monthly data bill: ₹{bill:.2f}" if usage >= 0 else "")
