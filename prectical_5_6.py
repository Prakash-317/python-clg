n = int(input("Enter Size of a List: "))
lst = []

for i in range(n):
    s = input("Enter element of a list: ")
    lst.append(s)


lengths = []
for word in lst:
    lengths.append(len(word))

print("Original List :", lst)
print("Output List   :", lengths)
