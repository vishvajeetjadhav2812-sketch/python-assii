"""Unit 3 - Q2: String Slicing and String Formatting"""

if __name__ == "__main__":
    full_name = input("Enter full name (First Last): ").strip()
    email = input("Enter email address: ").strip()
    mobile = input("Enter mobile number: ").strip()

    print("First char [0]:", full_name[0], "| Last char [-1]:", full_name[-1])

    space_idx = full_name.find(" ")
    if space_idx != -1:
        first_name = full_name[:space_idx]
        last_name = full_name[space_idx + 1:]
    else:
        first_name, last_name = full_name, ""

    reversed_name = full_name[::-1]

    if "@" in email:
        at_idx = email.index("@")
        username, domain = email[:at_idx], email[at_idx + 1:]
    else:
        username, domain = email, ""

    last_four = mobile[-4:] if len(mobile) >= 4 else mobile

    print(f"[f-string] Name: {full_name} ({first_name} / {last_name}) | Reversed: {reversed_name}")
    print("[format()] User: {} | Domain: {}".format(username, domain))
    print("[%%-fmt]   Last 4 digits: %s" % last_four)
