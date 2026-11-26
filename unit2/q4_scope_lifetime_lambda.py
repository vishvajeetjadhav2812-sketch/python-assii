"""Unit 2 - Q4: Scope, Lifetime and Lambda Functions"""

global_counter = 10


def demonstrate_scope():
    local_msg = "Hello from local scope"
    print("Inside function -> local_msg:", local_msg)
    print("Inside function -> reading global_counter:", global_counter)

    global global_counter
    global_counter += 5
    print("Inside function -> modified global_counter:", global_counter)


if __name__ == "__main__":
    demonstrate_scope()
    print("Outside function -> global_counter after modification:", global_counter)

    square = lambda x: x ** 2
    cube = lambda x: x ** 3
    maximum = lambda a, b: a if a > b else b
    add_two = lambda a, b: a + b

    print("
--- Lambda Demonstrations ---")
    print("Square of 6:", square(6))
    print("Cube of 4:", cube(4))
    print("Max of 15 and 27:", maximum(15, 27))
    print("Sum of 12 and 18:", add_two(12, 18))
