"""
Q3 — Loops

Write a program to print:
1
2
3
4
5
6
7
8
9
10

Then modify it to print only even numbers from 1 to 10.
"""
print("printing 1 to 10")
for number in range(1, 11):
    print(number)

print("printing even to odd")
for number in range(1, 11):
    if number % 2 == 0:
        print(number)