
student = {
    'number': 119,
    'name': 'jayraj',
    'gender': 'bapu'
}

print(student)


key = input("Enter key to be searched: ")


if key in student:
    print(f"Key '{key}' is present in the dictionary with value: {student[key]}")
else:
    print(f"Key '{key}' is NOT present in the dictionary.")
