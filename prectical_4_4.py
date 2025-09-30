s = input("Enter string: ")
rev = s[::-1]
if s == rev:
    print(f"Given string {s} is Palindrome.")
else:
    print(f"Given string {s} is not Palindrome.")
