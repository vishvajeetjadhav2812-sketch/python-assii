"""Unit 2 - Q1: Functions and Function Arguments"""


def add(a, b=0):
    return a + b


def subtract(a, b=0):
    return a - b


def multiply(a, b=1):
    return a * b


def divide(a, b=1):
    if b == 0:
        return "Error: Division by zero is not allowed."
    return a / b


def calculate(a, b, operation="add"):
    if operation == "add":
        return add(a, b)
    elif operation == "subtract":
        return subtract(a, b)
    elif operation == "multiply":
        return multiply(a, b)
    elif operation == "divide":
        return divide(a, b)
    return "Invalid operation"


if __name__ == "__main__":
    print("Positional add(10, 5):", add(10, 5))
    print("Positional subtract(10, 5):", subtract(10, 5))
    print("Positional multiply(10, 5):", multiply(10, 5))
    print("Positional divide(10, 5):", divide(10, 5))

    print("Keyword subtract(b=3, a=10):", subtract(b=3, a=10))
    print("Keyword divide(b=2, a=20):", divide(b=2, a=20))

    print("Default operation calculate(8, 4):", calculate(8, 4))
    print("Explicit operation calculate(8, 4, 'multiply'):", calculate(8, 4, "multiply"))
