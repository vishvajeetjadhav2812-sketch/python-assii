"""Unit 3 - Q1: String Operations and String Methods"""

if __name__ == "__main__":
    sentence = input("Enter a sentence: ")
    print("Length:", len(sentence))
    print("Uppercase:", sentence.upper())
    print("Lowercase:", sentence.lower())

    trimmed = sentence.strip()
    print("Trimmed:", repr(trimmed))

    old_word = input("Enter word to replace: ")
    new_word = input("Enter replacement word: ")
    print("After replacement:", trimmed.replace(old_word, new_word))

    char = input("Enter a character to count: ")
    if char:
        print(f"Occurrences of '{char}':", trimmed.count(char))

    prefix = input("Enter starting substring to check: ")
    suffix = input("Enter ending substring to check: ")
    print(f"Starts with '{prefix}':", trimmed.startswith(prefix))
    print(f"Ends with '{suffix}':", trimmed.endswith(suffix))

    print("Concatenation:", trimmed + " - Python Practice")
    print("Repetition (x2):", (trimmed + " ") * 2)

    sub = input("Enter substring to check membership: ")
    print(f"'{sub}' in trimmed:", sub in trimmed)
    print(f"'{sub}' not in trimmed:", sub not in trimmed)
