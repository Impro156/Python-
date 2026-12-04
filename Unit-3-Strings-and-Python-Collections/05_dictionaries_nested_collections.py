"""Q5. Employee dictionary, CRUD, lookup and dictionary comprehension."""
employees = {
    1001: {"name": "Asha", "department": "HR", "salary": 35000},
    1002: {"name": "Rohan", "department": "IT", "salary": 52000},
    1003: {"name": "Meera", "department": "Finance", "salary": 48000},
}
print("Initial employee records:")
for employee_id, details in employees.items():
    print(employee_id, details)

# Add a new employee.
employees[1004] = {"name": "Kabir", "department": "Sales", "salary": 42000}
# Update an existing employee.
employees[1002]["salary"] = 56000
# Delete an employee safely.
employees.pop(1003, None)

print("\nKeys:", employees.keys())
print("Values:", employees.values())
print("Items:", employees.items())
search_id = int(input("\nEnter employee ID to search: "))
if search_id in employees:
    print("Employee found:", employees[search_id])
else:
    print("Employee not found.")

minimum_salary = float(input("Show employees earning above salary: ₹"))
high_earners = {
    employee_id: details
    for employee_id, details in employees.items()
    if details["salary"] > minimum_salary
}
print("Employees above salary threshold:", high_earners)
