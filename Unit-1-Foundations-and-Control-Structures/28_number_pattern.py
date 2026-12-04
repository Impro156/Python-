"""Q28. Number triangle pattern using nested loops."""
rows = int(input("Enter number of rows: "))
if rows <= 0:
    print("Rows must be positive.")
else:
    for i in range(1, rows + 1):
        for j in range(1, i + 1):
            print(j, end=" ")
        print()
