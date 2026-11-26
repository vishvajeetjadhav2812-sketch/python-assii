"""Unit 4 - Q4 (Part 3): Standard Library - datetime"""

from datetime import datetime, date

if __name__ == "__main__":
    now = datetime.now()
    print("Current date and time:", now.strftime("%Y-%m-%d %H:%M:%S"))
    print(f"Day: {now.day}, Month: {now.month}, Year: {now.year}")

    start_date = date(2026, 1, 1)
    end_date = date(2026, 11, 26)
    print("Difference in days:", (end_date - start_date).days)
