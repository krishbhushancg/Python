# 3. Read the First Two Lines
# Use readline() to display only the first two lines of subjects.txt without adding extra blank lines.

# Input (subjects.txt):

# Python
# Git
# Mathematics
# Expected output:

# Python
# Git


f=open("subject.txt","r",encoding="utf-8")

a=f.readline()
b=f.readline()

print(a,b)
f.close()