numbers = list(map(int, input("Enter numbers separated by space: ").split()))
x = int(input("Enter element to count: "))

print(f"Total occurrences of {x} is {numbers.count(x)}")
