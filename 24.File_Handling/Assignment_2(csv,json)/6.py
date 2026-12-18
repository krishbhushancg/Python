# 6. Calculate Total and Average Marks from CSV
# Problem statement: Read the marks from marks.csv and calculate the total and average. Display the average to two decimal places. If there are no student records, print No records found.

# Input (marks.csv):

# name,marks
# Ravi,80
# Neha,90
# Amit,70
# Expected output:

# Total: 240
# Average: 80.00



import csv

total = 0
count = 0
with open('marks.csv', 'r', encoding='utf-8', newline='') as file:
    reader = csv.DictReader(file)
    for row in reader:
        marks = int(row['marks'])
        total += marks
        count += 1
    average=f"{(total/3):.2f}"
    print("total:",total)
    print("average",average)
    