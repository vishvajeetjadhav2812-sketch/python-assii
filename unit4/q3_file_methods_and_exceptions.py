"""Unit 4 - Q3: File Methods and Exception Handling"""

if __name__ == "__main__":
    filename = input("Enter filename to open (e.g., student.txt): ").strip()
    try:
        f = open(filename, "r")
    except FileNotFoundError:
        print(f"Error: File '{filename}' was not found.")
    except PermissionError:
        print(f"Error: Permission denied while opening '{filename}'.")
    else:
        try:
            print("File Name:", f.name)
            print("File Mode:", f.mode)

            print("
First line (readline()):", repr(f.readline()))
            print("Pointer after readline() (tell()):", f.tell())

            f.seek(0)
            print("Pointer after seek(0):", f.tell())
            print("
Full read():
" + f.read())

            f.seek(0)
            print("readlines():", f.readlines())
        finally:
            f.close()
            print("File closed cleanly.")
    finally:
        print("File operation block finished.")
