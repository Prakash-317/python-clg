n = int(input("Enter Size of a List: "))
lst = []

for i in range(n):
    s = input("Enter element of a list: ")
    lst.append(s)


rev_lst = []
for word in lst:
    rev_lst.append(word[::-1])

print("Original List :", lst)
print("Output List   :", rev_lst)
