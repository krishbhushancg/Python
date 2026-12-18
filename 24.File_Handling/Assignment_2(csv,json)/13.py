# 13. Generate a Department-wise Salary Summary
# Problem statement: Read employees.csv and calculate the employee count and total salary for each department. Save the summary in summary.json, using department names as dictionary keys and numeric values for counts and salaries.

# Input (employees.csv):

# name,department,salary
# Ravi,IT,30000
# Neha,HR,25000
# Amit,IT,40000
# Priya,HR,35000
# Expected output (summary.json):

# {
#     "IT": {"count": 2, "total_salary": 70000},
#     "HR": {"count": 2, "total_salary": 60000}
# }


import csv
import json

summary = {}

with open("employees1.csv", "r") as f:
    reader = csv.DictReader(f)

    for row in reader:
        dept = row["department"]
        salary = int(row["salary"])

        if dept not in summary:
            summary[dept] = {
                "count": 0,
                "total_salary": 0
            }

        summary[dept]["count"] += 1
        summary[dept]["total_salary"] += salary

with open("summary.json", "w") as f:
    json.dump(summary, f, indent=4)
