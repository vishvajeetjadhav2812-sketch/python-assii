"""Unit 3 - Q5: Dictionaries, Dictionary Comprehension and Nested Collections"""

if __name__ == "__main__":
    employees = {
        101: {"name": "Rohan Kulkarni", "department": "Engineering", "salary": 75000},
        102: {"name": "Sneha Patil", "department": "HR", "salary": 52000},
        103: {"name": "Vikram Joshi", "department": "Engineering", "salary": 88000},
    }

    employees[104] = {"name": "Pooja Deshmukh", "department": "Finance", "salary": 64000}
    employees[102]["salary"] = 58000
    del employees[104]

    print("Keys:", list(employees.keys()))
    print("Values:", list(employees.values()))
    for emp_id, info in employees.items():
        print(f"  ID {emp_id}: {info}")

    search_id = int(input("
Enter Employee ID to search: "))
    print("Search result:", employees.get(search_id, "Employee not found."))

    threshold = 60000
    high_earners = {
        emp_id: info["name"]
        for emp_id, info in employees.items()
        if info["salary"] > threshold
    }
    print(f"
Employees earning above {threshold}:", high_earners)
