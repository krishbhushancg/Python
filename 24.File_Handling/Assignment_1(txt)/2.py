# 2. Read an Entire File
# Open message.txt in read mode, display its entire content using read(), and close the file.

# Input (message.txt):

# Hello Students
# Welcome to Python

f=open("message.txt","r",encoding="utf-8")
print(f.read())
f.close()
