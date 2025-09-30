# n = int(input("Enter any number: "))

# is_prime = 1

# if n <= 1:
#     is_prime = 0
# else:
#     for i in range(2, n):
#         if n % i == 0:
#             is_prime = 0
#             break

# if is_prime:
#     print(n, "is Prime.")
# else:
#     print(n, "is not Prime.")

#jornal

x = int(input("Enter first number: "))
y = int(input("Enter second number: "))

print(f"Prime numbers between {x} and {y} are:")

for n in range(x, y + 1):
    if n > 1:  
        is_prime = 0
        for i in range(2, n):
            if n % i == 0:
                is_prime = 1
                break
            
        if is_prime==0:
            print(n, end=", ")
