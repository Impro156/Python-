"""Q3. File methods, pointer position and file exceptions."""
filename = input("Enter an existing text file path: ")
try:
    with open(filename, "r", encoding="utf-8") as file:
        print("File name:", file.name)
        print("File mode:", file.mode)
        print("Initial position:", file.tell())
        print("\nread() result:")
        print(file.read())
        print("Position after read():", file.tell())
        file.seek(0)
        print("\nreadline() result:")
        print(file.readline())
        file.seek(0)
        print("\nreadlines() result:")
        print(file.readlines())
    print("File operations completed.")
except FileNotFoundError:
    print("Error: the specified file does not exist.")
except PermissionError:
    print("Error: permission denied while opening the file.")
except OSError as error:
    print("File system error:", error)
finally:
    print("File operation attempt finished.")
