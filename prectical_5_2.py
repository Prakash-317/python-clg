
# lst = [10, 12, 30, 12, 15, 12, 45, 66]


# result = []
# for i in lst:
#     if i not in result:
#         result.append(i)

# print("Given list:", lst)
# print("Resultant list:", result)



def unique_elements(list1):
    return list(set(list1))

a = [10, 12, 30, 12, 15, 12, 45, 66]
b = unique_elements(a)

print(f"Input list: {a}")
print(f"Output list: {b}")
