def menu():
    print("\nString Operations")
    print("1. Upper")
    print("2. Lower")
    print("3. Reverse")
    print("4. Length")
    print("0. Exit")
    ch = int(input("Enter your choice: "))
    return ch


while True:
    ch = menu()
    if ch == 0:
        print("Exiting program...")
        break

    s = input("Enter your string: ")

    if ch == 1:
        print(f"Original string: {s}")
        print(f"Upper string is: {s.upper()}")
    elif ch == 2:
        print(f"Original string: {s}")
        print(f"Lower string is: {s.lower()}")
    elif ch == 3:
        print(f"Original string: {s}")
        print(f"Reverse string is: {s[::-1]}")
    elif ch == 4:
        print(f"Original string: {s}")
        print(f"String length is: {len(s)}")
    else:
        print("Invalid choice! Try again.")
