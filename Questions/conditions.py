"""
Q2 — Conditions
Write a Python program that takes a student's marks and prints:

90–100 → Excellent
75–89  → Very Good
60–74  → Good
40–59  → Pass
Below 40 → Fail

Also handle an invalid mark such as -10 or 105.
"""

marks = int(input("enter marks : "))


if marks >= 90 and marks <= 100:
    print("Excellent")
elif marks >= 75 and marks <= 89:
    print("Very Good")
elif marks >= 60 and marks <= 74:
    print("Good")
elif marks >= 40 and marks <= 59:
    print("Pass")
elif marks >= 1 and marks < 40:
    print("Fail")
else:
    print("Invalid")
