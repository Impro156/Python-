"""Q5. Invoice for three products.
Assumptions: discount=10% when subtotal is at least ₹5,000;
GST=18% applied after discount. Rates are illustrative."""
subtotal = 0.0
for i in range(1, 4):
    price = float(input(f"Enter unit price of product {i}: ₹"))
    quantity = int(input(f"Enter quantity of product {i}: "))
    if price < 0 or quantity < 0:
        raise ValueError("Price and quantity cannot be negative.")
    subtotal += price * quantity
discount_rate = 0.10 if subtotal >= 5000 else 0.0
discount = subtotal * discount_rate
taxable_amount = subtotal - discount
gst = taxable_amount * 0.18
total = taxable_amount + gst
print(f"Subtotal: ₹{subtotal:.2f}")
print(f"Discount ({discount_rate:.0%}): ₹{discount:.2f}")
print(f"GST (18%): ₹{gst:.2f}")
print(f"Final payable amount: ₹{total:.2f}")
