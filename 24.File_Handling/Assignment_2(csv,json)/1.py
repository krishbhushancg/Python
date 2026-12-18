# 1. Read Student Records from a CSV File
# Problem statement: Read students.csv and print each student's name and marks. Do not print the header.

# Input (students.csv):

# name,marks
# Rahul,85
# Priya,92
# Amit,76
# Expected output:

# Rahul: 85
# Priya: 92
# Amit: 76

import csv

with open("./students.csv","r",encoding="utf-8") as f:
    reader=csv.DictReader(f)
    for row in reader:
        print(row["name"],":",row["marks"])