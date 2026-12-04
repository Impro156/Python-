"""Q5. Arithmetic using command-line arguments.
Run: python 05_command_line_arguments.py 12 4 +
"""
import argparse

parser = argparse.ArgumentParser(description="Perform basic arithmetic.")
parser.add_argument("first", type=float, help="First number")
parser.add_argument("second", type=float, help="Second number")
parser.add_argument("operation", choices=["+", "-", "*", "/"], help="Arithmetic operator")
args = parser.parse_args()

if args.operation == "+":
    result = args.first + args.second
elif args.operation == "-":
    result = args.first - args.second
elif args.operation == "*":
    result = args.first * args.second
else:
    if args.second == 0:
        parser.error("division by zero is not allowed")
    result = args.first / args.second
print(f"{args.first:g} {args.operation} {args.second:g} = {result:g}")
