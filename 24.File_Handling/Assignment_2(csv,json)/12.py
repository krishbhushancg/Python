# 12. Convert JSON to CSV
# Problem statement: Read employees.json and create employees.csv with the columns id,name,department in that order. Preserve the order of records and include the header even for an empty JSON list.

# Input (employees.json):

# [
#     {"id": 101, "name": "Ravi", "department": "IT"},
#     {"id": 102, "name": "Neha", "department": "HR"}
# ]
# Expected output (employees.csv):

# id,name,department
# 101,Ravi,IT
# 102,Neha,HR


import json
import csv

with open("employees.json", "r") as f:
    data = json.load(f)

with open("employees.csv", "w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=["id", "name", "department"])

    writer.writeheader()

    for employee in data:
        writer.writerow(employee)
