"""Q4. Convert a duration in seconds into hours, minutes and seconds."""
total_seconds = int(input("Enter duration in seconds: "))
if total_seconds < 0:
    print("Duration cannot be negative.")
else:
    hours = total_seconds // 3600
    minutes = (total_seconds % 3600) // 60
    seconds = total_seconds % 60
    print(f"{hours} hour(s), {minutes} minute(s), {seconds} second(s)")
