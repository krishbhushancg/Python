# 1. Create a Student File
# Create students.txt using write mode. Write the given name into the file and close it.

# Input: Rahul

# Expected file content (students.txt):

# Rahul

f=open("students.txt","w",encoding="utf-8")
f.write("Rahul")
f.close()

