"""Q12. Admission eligibility.
Illustrative criteria: at least 50% in each subject and 55% aggregate.
Change these constants if the institution specifies other criteria."""
maths = float(input("Mathematics marks (out of 100): "))
physics = float(input("Physics marks (out of 100): "))
chemistry = float(input("Chemistry marks (out of 100): "))
marks = [maths, physics, chemistry]
if any(m < 0 or m > 100 for m in marks):
    print("Marks must be between 0 and 100.")
else:
    average = sum(marks) / 3
    eligible = all(m >= 50 for m in marks) and average >= 55
    print(f"Overall percentage: {average:.2f}%")
    print("Eligible for admission." if eligible else "Not eligible for admission.")
