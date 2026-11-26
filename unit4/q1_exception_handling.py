"""Unit 4 - Q1: Exception Handling"""


class UnderageError(Exception):
    """Raised when entered age is less than 18."""


if __name__ == "__main__":
    sample_list = [10, 20, 30, 40]
    try:
        num1 = int(input("Enter numerator: "))
        num2 = int(input("Enter denominator: "))
        div_result = num1 / num2

        idx = int(input(f"Enter list index (0 to {len(sample_list) - 1}): "))
        item = sample_list[idx]

        age = int(input("Enter age: "))
        if age < 18:
            raise UnderageError("Age must be at least 18.")
    except ZeroDivisionError:
        print("Error: Cannot divide by zero.")
    except ValueError:
        print("Error: Invalid integer value entered.")
    except IndexError:
        print("Error: List index is out of range.")
    except UnderageError as e:
        print("Custom Error:", e)
    else:
        print(f"All operations succeeded! Division: {div_result:.2f}, Item: {item}, Age: {age}")
    finally:
        print("Execution of try-except-else-finally block complete.")
