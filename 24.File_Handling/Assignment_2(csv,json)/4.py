# 4. Read a JSON Dictionary
# Problem statement: Read student.json and display the student's name, age and course.

# Input (student.json):

# {"name": "Priya", "age": 19, "course": "Python"}
# Expected output:

# Name: Priya
# Age: 19
# Course: Python

import json

with open("./student.json","r",encoding="utf-8",newline="") as f:
    result=json.load(f)
  
print("Name:",result["name"])
print("Age:",result["age"])
print("Result:",result["course"])