"""Q2. Write, read, append and read student.txt."""
filename = "student.txt"

# Write mode creates a new file or replaces its previous contents.
with open(filename, "w", encoding="utf-8") as file:
    name = input("Student name: ")
    roll = input("Roll number: ")
    file.write(f"Name: {name}, Roll number: {roll}\n")

print("\nComplete file contents:")
with open(filename, "r", encoding="utf-8") as file:
    print(file.read())

# Append mode adds a record without removing existing content.
with open(filename, "a", encoding="utf-8") as file:
    more = input("Additional student record to append: ")
    file.write(more + "\n")

print("\nRead line by line:")
file = open(filename, "r", encoding="utf-8")
for line in file:
    print(line.rstrip())
file.close()  # Explicit close() demonstration; with-block is safer in normal use.
