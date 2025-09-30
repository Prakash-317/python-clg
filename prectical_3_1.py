n = int(input("Enter value of N: "))

fact = 1
for i in range(1, n + 1):
    fact *= i

print("Factorial of", n, "is", fact)
