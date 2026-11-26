"""Unit 3 - Q4: Tuples, Sets and Set Operations"""

if __name__ == "__main__":
    roll_tuple = (101, 102, 103, 104, 105)
    print("Roll tuple:", roll_tuple)
    for r in roll_tuple:
        print("  Roll:", r)

    print("Index 0:", roll_tuple[0], "| Index -2:", roll_tuple[-2])
    print("Slice [1:4]:", roll_tuple[1:4])
    print("Concatenated tuple:", roll_tuple + (106, 107))

    course_a = {101, 102, 103, 104}
    course_b = {103, 104, 105, 106}
    print("
Course A:", course_a)
    print("Course B:", course_b)
    print("Union:", course_a | course_b)
    print("Intersection:", course_a & course_b)
    print("Difference (A - B):", course_a - course_b)
    print("Symmetric Difference:", course_a ^ course_b)

    sub_set = {101, 102}
    print("Is {101, 102} subset of Course A?", sub_set.issubset(course_a))
    print("Is Course A superset of {101, 102}?", course_a.issuperset(sub_set))

    course_a.add(108)
    course_a.discard(102)
    print("Updated Course A:", course_a)

    even_squares = {x ** 2 for x in range(1, 11) if x % 2 == 0}
    print("Set of squares of even numbers (1..10):", even_squares)
