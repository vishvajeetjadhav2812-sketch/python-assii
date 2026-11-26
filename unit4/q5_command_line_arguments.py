"""Unit 4 - Q5: Command-Line Arguments Calculator"""

import sys

if __name__ == "__main__":
    if len(sys.argv) != 4:
        print("Usage: python q5_command_line_arguments.py <num1> <operator> <num2>")
        print("Example: python q5_command_line_arguments.py 12 + 8")
        sys.exit(1)

    try:
        num1 = float(sys.argv[1])
        op = sys.argv[2]
        num2 = float(sys.argv[3])
    except ValueError:
        print("Error: First and third arguments must be valid numbers.")
        sys.exit(1)

    if op == "+":
        result = num1 + num2
    elif op == "-":
        result = num1 - num2
    elif op == "*":
        result = num1 * num2
    elif op == "/":
        if num2 == 0:
            print("Error: Division by zero is not allowed.")
            sys.exit(1)
        result = num1 / num2
    else:
        print(f"Error: Unsupported operator '{op}'. Use +, -, *, or /.")
        sys.exit(1)

    print(f"{num1} {op} {num2} = {result}")
