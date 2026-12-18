# 3. Append an Employee to a CSV File
# Problem statement: Append the given employee record to employees.csv without removing existing records or repeating the header.

# Input (employees.csv):

# id,name
# 101,Ravi
# 102,Neha
# New record:

# [103, "Amit"]
# Expected output (employees.csv):

# id,name
# 101,Ravi
# 102,Neha
# 103,Amit


import csv
with open("./employees.csv","a",encoding="utf=8",newline="") as f:
    writer=csv.writer(f)
    writer.writerow([103, "Amit"])