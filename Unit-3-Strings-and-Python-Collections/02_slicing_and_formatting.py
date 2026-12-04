"""Q2. String slicing, indexing and formatting for student details."""
name = input("Full name: ").strip()
email = input("Email address: ").strip()
mobile = input("Mobile number: ").strip()
parts = name.split()
first_name = parts[0] if parts else ""
last_name = parts[-1] if len(parts) > 1 else ""
if "@" in email:
    username, domain = email.split("@", 1)
else:
    username, domain = email, "(invalid email: missing @)"
print("\n--- Student Information ---")
print(f"First name: {first_name}")
print(f"Last name: {last_name}")
print(f"Reversed name: {name[::-1]}")
print(f"Email username: {username}")
print(f"Email domain: {domain}")
print(f"Last four mobile digits: {mobile[-4:]}")
print("First character (positive index):", name[0] if name else "N/A")
print("Last character (negative index):", name[-1] if name else "N/A")
print("format() example: Name: {}".format(name))
print("Percent formatting example: Mobile: %s" % mobile)
