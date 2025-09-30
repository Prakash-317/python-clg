def split_odd_even(lst):
    odd = []
    even = []
    for num in lst:
        if num % 2 == 0:
            even.append(num)
        else:
            odd.append(num)
    return odd, even



numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
print("Original list of integers:", numbers)

odd_list, even_list = split_odd_even(numbers)

print("Odd numbers list:", odd_list)
print("Even numbers list:", even_list)
