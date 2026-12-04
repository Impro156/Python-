"""Q3. List methods, operators and list comprehensions."""
numbers = [int(x) for x in input("Enter integers separated by spaces: ").split()]
if not numbers:
    print("List is empty.")
else:
    position = int(input(f"Insert position (0 to {len(numbers)}): "))
    value = int(input("Value to insert: "))
    if 0 <= position <= len(numbers):
        numbers.insert(position, value)
    else:
        print("Invalid insertion position; list unchanged.")
    remove_value = int(input("Value to remove (if present): "))
    if remove_value in numbers:
        numbers.remove(remove_value)
    print("List after insert/remove:", numbers)
    extra = [100, 200]
    numbers.extend(extra)
    print("After extend:", numbers)
    numbers.append(300)
    print("After append:", numbers)
    popped = numbers.pop()
    print("Popped element:", popped)
    ascending = sorted(numbers)
    descending = sorted(numbers, reverse=True)
    print("Ascending:", ascending)
    print("Descending:", descending)
    print("Maximum:", max(numbers), "Minimum:", min(numbers), "Sum:", sum(numbers))
    print("Concatenation:", numbers + [400, 500])
    print("Repetition:", numbers * 2)
    print("First element:", numbers[0], "Membership of 100:", 100 in numbers)
    print("Even numbers:", [n for n in numbers if n % 2 == 0])
    print("Odd numbers:", [n for n in numbers if n % 2 != 0])
    print("Squares:", [n ** 2 for n in numbers])
    numbers.sort()
    numbers.reverse()
    print("After sort() then reverse():", numbers)
