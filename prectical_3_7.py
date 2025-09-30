n = int(input("Enter number of rows: "))

for i in range(1, n + 1):
    for j in range(65, 65 + i):   # ASCII value of 'A' is 65
        print(chr(j), end=" ")
    print()
