n = int(input("Enter any number: "))

rev = 0
temp = n
while temp > 0:
    digit = temp % 10
    rev = rev * 10 + digit
    temp /= 10


if n == rev:
    print(n, "is Palindrome.")
else:
    print(n, "is not Palindrome.")
