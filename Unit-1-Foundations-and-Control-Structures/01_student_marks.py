"""Q1. Total, average and percentage for five subjects."""
marks = [float(input(f"Enter marks for subject {i}: ")) for i in range(1, 6)]
if any(mark < 0 or mark > 100 for mark in marks):
    print("Marks must be between 0 and 100.")
else:
    total = sum(marks)
    average = total / len(marks)
    # Each subject is out of 100, so total possible marks are 500.
    percentage = total / 500 * 100
    print(f"Total marks: {total:g}/500")
    print(f"Average marks: {average:.2f}")
    print(f"Percentage: {percentage:.2f}%")
