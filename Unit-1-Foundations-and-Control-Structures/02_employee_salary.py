"""Q2. Salary calculation. Assumptions: DA=10%, HRA=20% of basic;
tax=5% of gross salary. These rates are illustrative because the question
does not specify rates."""
basic = float(input("Enter basic salary: ₹"))
if basic < 0:
    print("Salary cannot be negative.")
else:
    da = basic * 0.10
    hra = basic * 0.20
    gross = basic + da + hra
    tax = gross * 0.05
    net = gross - tax
    print(f"DA (10%): ₹{da:.2f}")
    print(f"HRA (20%): ₹{hra:.2f}")
    print(f"Gross salary: ₹{gross:.2f}")
    print(f"Tax (5% of gross): ₹{tax:.2f}")
    print(f"Net salary: ₹{net:.2f}")
