# 5. Append a New Student
# Append the given student name to students.txt without deleting existing content. Assume the existing last line ends with a newline.

# Input (students.txt):

# Rahul
# Priya
# New name: Amit

# Expected file content:

# Rahul
# Priya
# Amit

f=open("./students.txt","a",encoding="utf-8")
f.write("Amit")
f.close()