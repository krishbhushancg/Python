# 14. Generate a Student Result Report
# Read marks.txt, where each line contains a student name (one word) and an integer mark separated by a space. Write each name and result to result.txt. Marks of 40 or above are Pass; lower marks are Fail. Ignore blank lines.

# Input (marks.txt):

# Rahul 85
# Priya 39
# Amit 40
# Neha 92
# Expected file content (result.txt):

# Rahul Pass
# Priya Fail
# Amit Pass
# Neha Pass

f=open("./marks1.txt","r",encoding="utf-8")
g=open("result.txt","w",encoding="utf-8")

for i in f:
    if i.strip():
        name,marks=i.split()
        marks=int(marks)

        if marks>=40:
            g.write(name+" pass\n")
        else:
            g.write(name+" fail\n")
f.close()
g.close()