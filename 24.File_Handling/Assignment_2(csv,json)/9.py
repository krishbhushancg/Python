# 9. Find the Highest Scoring Student from JSON
# Problem statement: Read the list of student dictionaries in students.json. Display every student tied for the highest marks, in original order. For an empty list, print No students found.

# Input (students.json):

# [
#     {"name": "Ravi", "marks": 85},
#     {"name": "Neha", "marks": 95},
#     {"name": "Amit", "marks": 95}
# ]
# Expected output:

# Neha: 95
# Amit: 95



import json

with open("students.json", "r") as f:
    data = json.load(f)

if len(data) == 0:
    print("No students found")

else:
    highest = max(data, key=lambda x: x["marks"])["marks"]

    for student in data:
        if student["marks"] == highest:
            print(student["name"], ":", student["marks"])
                                                               