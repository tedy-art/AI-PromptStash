# Calculate the average.

numbers = [10, 25, 7, 42, 18, 3]
new_list = numbers
total = 0
count = 0

for i in new_list:
    count += 1
    total += i
print(f"number of elements: {count} \ntotal sum : {total}")
AVG = total / count
print(f"average number: {AVG}")