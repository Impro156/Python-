"""Q13. Basic ATM withdrawal simulation. Demo PIN is 1234."""
correct_pin = "1234"
entered_pin = input("Enter 4-digit PIN: ")
balance = float(input("Enter account balance: ₹"))
amount = float(input("Enter withdrawal amount: ₹"))
if entered_pin != correct_pin:
    print("Incorrect PIN. Transaction declined.")
elif balance < 0 or amount <= 0:
    print("Invalid balance or withdrawal amount.")
elif amount > balance:
    print("Insufficient balance.")
else:
    balance -= amount
    print("Please collect your cash.")
    print(f"Remaining balance: ₹{balance:.2f}")
