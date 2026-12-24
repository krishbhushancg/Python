# 11. Count a chosen value
# Read a list of integers. Read a target integer on the next line. Print how often it appears, or 0 if it is missing.

# Input

# 4 2 4 7 4 8
# 4
# Output

# Count = 3


a=[4, 2, 4 ,7 ,4 ,8 ]
b=4

count=0

for i in a:
    if i==b:
        count+=1

print("count",count)

    