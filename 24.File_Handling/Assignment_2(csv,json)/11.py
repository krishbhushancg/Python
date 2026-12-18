# 11. Convert CSV to JSON
# Problem statement: Convert every record from students.csv into a dictionary and save the list of dictionaries in students.json. Store marks as integers, not strings. A header-only CSV should produce an empty JSON list.

# Input (students.csv):

# name,marks
# Ravi,85
# Neha,92
# Expected output (students.json):

# [
#     {"name": "Ravi", "marks": 85},
#     {"name": "Neha", "marks": 92}
# ]



import csv
import json

students = []

with open("students1.csv", "r") as f:
    reader = csv.DictReader(f)

    for row in reader:
        row["marks"] = int(row["marks"])
        students.append(row)

with open("students1.json", "w") as f:
    json.dump(students, f, indent=4)
