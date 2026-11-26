"""Main program demonstrating module and package imports."""

import arithmetic
from arithmetic import add, multiply
from student import format_student_details, calculate_grade

if __name__ == "__main__":
    print("Full module arithmetic.subtract(20, 7):", arithmetic.subtract(20, 7))
    print("Imported add(10, 15):", add(10, 15))
    print("Imported multiply(6, 7):", multiply(6, 7))

    print(format_student_details("Vishwajeet Jadhav", 101, "MCA"))
    print("Grade:", calculate_grade(82.5))
