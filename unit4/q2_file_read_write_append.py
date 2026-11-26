"""Unit 4 - Q2: File Handling - Read, Write and Append"""

if __name__ == "__main__":
    filename = "student.txt"

    f = open(filename, "w")
    f.write("101, Vishwajeet Jadhav, MCA
")
    f.write("102, Priya Nair, MCA
")
    f.close()

    f = open(filename, "r")
    print("--- Complete File Contents ---")
    print(f.read())
    f.close()

    f = open(filename, "a")
    f.write("103, Karan Verma, MCA
")
    f.write("104, Neha Joshi, MCA
")
    f.close()

    f = open(filename, "r")
    print("--- Line by Line (readline) ---")
    line = f.readline()
    while line:
        print(line.strip())
        line = f.readline()
    f.close()

    f = open(filename, "r")
    print("--- All Lines (readlines) ---")
    for i, l in enumerate(f.readlines(), start=1):
        print(f"Line {i}: {l.strip()}")
    f.close()
