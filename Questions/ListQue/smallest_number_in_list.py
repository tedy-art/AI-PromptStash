# 2. Find the smallest number.

numbers = [10, 25, 7, 42, 18, 3]
sl = numbers
smallest = sl[0]
for i in sl:
    if i < smallest:
        smallest = i
print(smallest)