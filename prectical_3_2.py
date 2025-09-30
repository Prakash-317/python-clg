n = int(input("Enter the value of N: "))

a, b = 1, 1
print("Fibonacci Series:", end=" ")

for i in range(n):
    c = a + b
    print(a, end=" ")
    a = b
    b = c
