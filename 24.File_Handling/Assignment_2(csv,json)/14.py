# 14. Generate a Student Result Report
# Problem statement: Read results.json. Calculate each student's total, average and result. A student passes only if every subject has marks greater than or equal to 40. Write the report to report.csv with averages formatted to two decimal places. Each student has at least one subject.

# Input (results.json):

# [
#     {"name": "Ravi", "marks": {"Python": 80, "Git": 70}},
#     {"name": "Neha", "marks": {"Python": 95, "Git": 85}},
#     {"name": "Amit", "marks": {"Python": 35, "Git": 75}}
# ]
# Expected output (report.csv):

# name,total,average,result
# Ravi,150,75.00,Pass
# Neha,180,90.00,Pass
# Amit,110,55.00,Fail


import json
import csv

with open("results.json", "r") as f:
    data = json.load(f)

with open("report.csv", "w", newline="") as f:
    writer = csv.writer(f)

    writer.writerow(["name", "total", "average", "result"])

    for student in data:
        name = student["name"]
        marks = student["marks"]

        total = (sum(marks.values()))
        average = total / len(marks)

        result = "Pass"

        for subject in marks:
            if marks[subject] < 40:
                result = "Fail"
                break

        writer.writerow([name, total, f"{average:.2f}", result])
