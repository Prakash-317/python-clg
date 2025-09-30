def count_characters(s):
    upper = lower = digit = other = 0

    for ch in s:
        if ch.isupper():
            upper += 1
        elif ch.islower():
            lower += 1
        elif ch.isdigit():
            digit += 1
        else:
            other += 1

    print("No. of Upper case characters :", upper)
    print("No. of Lower case characters :", lower)
    print("No. of Digits :", digit)
    print("No. of Other Characters :", other)



text = input("Enter a string: ")
count_characters(text)
