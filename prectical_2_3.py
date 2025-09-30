a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

if a > b:
    print(a, "is Largest")
    print(b, "is Smallest")
elif b > a:
    print(b, "is Largest")
    print(a, "is Smallest")
else:
    print("Both numbers are Equal")
