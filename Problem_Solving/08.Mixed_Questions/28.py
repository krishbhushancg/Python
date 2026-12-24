# 28. Find the top scorer
# Read space-separated student names on the first line and their scores on the second. Store each name and its corresponding integer value in a dictionary. Print the name and score of the student with the highest score. Assume only one student has the highest score.

# Input

# Ira Dev Noor
# 75 88 93
# Output

# Name = Noor
# Score = 93



a = ["Ira", "Dev", "Noor"]
b = [75, 88, 93]

c = {}

for i in range(len(a)):
    c[a[i]] = b[i]
    

high=c["Ira"]
name=""

for i,j in c.items():
    if j>high:
        high=j
        name=i

print("name",name)
print("score",high)