"""Unit 2 - Q2: Variable-Length Arguments (*args and **kwargs) and Return Statement"""


def evaluate_student(name, *marks, **details):
    if not marks:
        return 0, 0.0, 0
    total = sum(marks)
    average = total / len(marks)
    highest = max(marks)
    return total, average, highest


def display_result(name, *marks, **details):
    total, average, highest = evaluate_student(name, *marks, **details)
    print("
--- Student Result ---")
    print(f"Name      : {name}")
    for key, value in details.items():
        print(f"{key.capitalize():<10}: {value}")
    print(f"Marks     : {list(marks)}")
    print(f"Total     : {total}")
    print(f"Average   : {average:.2f}")
    print(f"Highest   : {highest}")


if __name__ == "__main__":
    student_name = input("Enter student name: ")
    roll_no = input("Enter roll number: ")
    student_class = input("Enter class: ")
    marks_input = [float(x) for x in input("Enter marks separated by spaces: ").split()]
    display_result(student_name, *marks_input, roll_number=roll_no, class_name=student_class)
