"""Functions for student results."""
def calculate_result(marks):
    if not marks: raise ValueError("Enter at least one mark.")
    return sum(marks), sum(marks) / len(marks), max(marks)
