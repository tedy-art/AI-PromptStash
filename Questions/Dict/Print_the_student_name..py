"""
Dictionaries
Given:
student = {
    "name": "Rahul",
    "age": 20,
    "marks": 85
}

Write Python code to:
1. Print the student's name.
2. Change marks to 92.
3. Add "course": "BCA".
4. Check whether "email" exists.
5. Print all keys and values.
"""

# 1. Print the student's name.
student = {
    "name": "Rahul",
    "age": 20,
    "marks": 85
}
print(f"student name: {student['name']}")
student["marks"] = 92
print(f"student marks: {student['marks']}")
student["course"] = "BCA"
print(f"student course: {student['course']}")
if "email" in student:
    print(True)
else:
    print(False)
for key, value in student.items():
    print(f"{key}: {value}")