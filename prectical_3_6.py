n = int(input("Enter any number: "))

print("Original number is", n)

rev = 0
temp = n
while temp > 0:
    digit = temp % 10
    rev = rev * 10 + digit
    temp //= 10

print("Reverse of a number is", rev)
