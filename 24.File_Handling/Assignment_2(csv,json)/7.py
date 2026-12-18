# 7. Filter Passed Students into a New CSV File
# Problem statement: Read students.csv and write students with marks greater than or equal to 40 into passed.csv. Include the header even if nobody passes.

# Input (students.csv):

# name,marks
# Ravi,35
# Neha,90
# Amit,40
# Priya,65
# Expected output (passed.csv):

# name,marks
# Neha,90
# Amit,40
# Priya,65




import csv

with open("./student.csv", "r", encoding="utf-8") as f:
    reader = csv.reader(f)
    header = next(reader)

    with open("./passed.csv", "w", newline="") as file:
        writer = csv.writer(file)

        writer.writerow(header)

        for row in reader:
            if len(row) >= 2:
                if int(row[1]) >= 40:
                    writer.writerow(row)

