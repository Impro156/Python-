"""Q4. Global/local scope, lifetime and lambda functions."""
global_count = 10  # Global variable remains available throughout the program.

def demonstrate_scope():
    local_message = "I exist only while this function is executing."
    global global_count
    global_count += 1
    print("Inside function - local:", local_message)
    print("Inside function - updated global:", global_count)

demonstrate_scope()
print("Outside function - global:", global_count)
# local_message is not accessible here because it belongs to the function scope.

square = lambda n: n ** 2
cube = lambda n: n ** 3
maximum = lambda a, b: a if a > b else b
addition = lambda a, b: a + b
x, y = 4, 7
print("Square:", square(x))
print("Cube:", cube(x))
print("Maximum:", maximum(x, y))
print("Addition:", addition(x, y))
