# Q12. Class Topper
# Using the students dictionary from Q11, find the student with the highest total marks.

students = {
    "Aisha": {"Maths": 85, "Science": 96, "English": 78},
    "Rahul": {"Maths": 62, "Science": 58, "English": 70},
    "Meena": {"Maths": 95, "Science": 92, "English": 98}
}

highest = 0
topper = ""

for name in students:
    total = sum(students[name].values())

    if total > highest:
        highest = total
        topper = name

print(topper)