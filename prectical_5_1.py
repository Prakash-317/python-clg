
n = int(input("Enter Size of a List: "))
lst = []

for i in range(n):
    elem = int(input("Enter elements of a list: "))
    lst.append(elem)

print("Given list:", lst)


smallest = min(lst)
largest = max(lst)

print("Smallest number:", smallest)
print("Largest number:", largest)
