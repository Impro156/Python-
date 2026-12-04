"""Q30. Class statistics for N students."""
count = int(input("Enter number of students: "))
if count <= 0:
    print("Number of students must be positive.")
else:
    marks = [float(input(f"Enter marks for student {i}: ")) for i in range(1, count + 1)]
    if any(mark < 0 or mark > 100 for mark in marks):
        print("Each mark must be between 0 and 100.")
    else:
        passed = sum(mark >= 40 for mark in marks)  # Pass mark assumed to be 40.
        failed = count - passed
        print(f"Class average: {sum(marks) / count:.2f}")
        print(f"Highest marks: {max(marks):.2f}")
        print(f"Lowest marks: {min(marks):.2f}")
        print(f"Passed students: {passed}")
        print(f"Failed students: {failed}")
        print(f"Students scoring above 75%: {sum(mark > 75 for mark in marks)}")
