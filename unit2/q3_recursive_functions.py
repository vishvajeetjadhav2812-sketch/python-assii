"""Unit 2 - Q3: Recursive Functions (Factorial and Fibonacci Series)"""


def factorial(n):
    if n < 0:
        return "Factorial is not defined for negative numbers."
    if n in (0, 1):
        return 1
    return n * factorial(n - 1)


def fibonacci_term(index):
    if index <= 0:
        return 0
    elif index == 1:
        return 1
    return fibonacci_term(index - 1) + fibonacci_term(index - 2)


def fibonacci_series(n):
    if n <= 0:
        return []
    return fibonacci_series(n - 1) + [fibonacci_term(n - 1)]


if __name__ == "__main__":
    num = int(input("Enter a non-negative integer for factorial: "))
    print(f"Factorial of {num} = {factorial(num)}")

    terms = int(input("Enter number of terms for Fibonacci series: "))
    print(f"Fibonacci series ({terms} terms): {fibonacci_series(terms)}")
