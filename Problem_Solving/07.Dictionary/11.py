# Q11. Student Report
# Given:

# students = {
#     "Aisha": {"Maths": 85, "Science": 96, "English": 78},
#     "Rahul": {"Maths": 62, "Science": 58, "English": 70},
#     "Meena": {"Maths": 95, "Science": 92, "English": 98}
# }
# Use items() and values() to print each student's subject marks, total and percentage (each subject is out of 100).

students = {
    "Aisha": {"Maths": 85, "Science": 96, "English": 78},
    "Rahul": {"Maths": 62, "Science": 58, "English": 70},
    "Meena": {"Maths": 95, "Science": 92, "English": 98}
}

a={}

for i,j in students.items():
    print(i)
    total=0
    for k,l in j.items():
        print(f"{k}=>{l}")
        total+=l
    percentage=total/len(j)
    print("total =>",total)
    print("percentage =>",percentage)
    print()


