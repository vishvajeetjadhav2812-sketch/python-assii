"""Unit 3 - Q3: List Operations and List Comprehension"""

if __name__ == "__main__":
    n = int(input("How many integers do you want to enter? "))
    numbers = [int(input(f"Enter integer {i + 1}: ")) for i in range(n)]
    print("Initial list:", numbers)

    pos = int(input("Enter index to insert 99: "))
    if 0 <= pos <= len(numbers):
        numbers.insert(pos, 99)
    print("After insert:", numbers)

    del_pos = int(input("Enter index to pop: "))
    if 0 <= del_pos < len(numbers):
        print("Popped:", numbers.pop(del_pos))
    print("After pop:", numbers)

    print("Ascending:", sorted(numbers))
    print("Descending:", sorted(numbers, reverse=True))
    if numbers:
        print("Max:", max(numbers), "| Min:", min(numbers), "| Sum:", sum(numbers))
        print("First [0]:", numbers[0], "| Last [-1]:", numbers[-1])

    print("Concatenation:", numbers + [100, 200])
    print("Repetition (x2):", [1, 2] * 2)
    print("Is 99 in list?", 99 in numbers)

    print("Even numbers:", [x for x in numbers if x % 2 == 0])
    print("Odd numbers:", [x for x in numbers if x % 2 != 0])
    print("Squares:", [x ** 2 for x in numbers])

    demo = [3, 1, 4]
    demo.append(2)
    demo.extend([5, 6])
    demo.insert(1, 10)
    demo.remove(10)
    demo.pop()
    demo.sort()
    demo.reverse()
    print("List methods demo final list:", demo)
