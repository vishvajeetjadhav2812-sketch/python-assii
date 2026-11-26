"""Unit 4 - Q4 (Part 2): Standard Library - random"""

import random

if __name__ == "__main__":
    print("Random integer (1 to 100):", random.randint(1, 100))

    items = ["Python", "Java", "C++", "SQL", "JavaScript"]
    print("Random choice:", random.choice(items))

    shuffled_items = items.copy()
    random.shuffle(shuffled_items)
    print("Shuffled list:", shuffled_items)
