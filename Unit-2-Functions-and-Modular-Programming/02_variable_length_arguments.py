"""Q2. Student marks using *args and **kwargs."""
def student_result(name, *marks, **details):
    if not marks:
        raise ValueError("At least one subject mark is required.")
    total = sum(marks)
    average = total / len(marks)
    highest = max(marks)
    return total, average, highest

name = input("Student name: ")
roll = input("Roll number: ")
student_class = input("Class: ")
marks = [float(value) for value in input("Enter subject marks separated by spaces: ").split()]
total, average, highest = student_result(name, *marks, roll_number=roll, student_class=student_class)
print(f"Student: {name} | Roll: {roll} | Class: {student_class}")
print(f"Total: {total:.2f} | Average: {average:.2f} | Highest: {highest:.2f}")
