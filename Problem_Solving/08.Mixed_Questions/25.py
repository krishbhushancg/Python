# Dictionaries
# 25. Look up a mark
# Read space-separated student names on the first line and their marks on the second. Store each name and its corresponding integer value in a dictionary. Read a name on the third line. Print the mark for that name or Not found if the name is missing.

# Input

# Riya Aman Neha
# 78 91 84
# Neha
# Output

# 84

a = ["riya", "aman", "neha"]
b = [78, 91, 84]

c = {}

for i in range(len(a)):
    c[a[i]] = b[i]

print(c)

d="neha"

print(c.get(d,"not found"))
