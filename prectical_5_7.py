n = int(input("Enter Size of a List: "))
lst = []

for i in range(n):
    s = input("Enter element of a list: ")
    lst.append(s)


first_letters = []
for word in lst:
    first_letters.append(word[0])

print("Original List :", lst)
print("Output List   :", first_letters)
