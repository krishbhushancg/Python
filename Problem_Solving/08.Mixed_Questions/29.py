# 29. Count word frequencies
# Read lowercase words. Use a dictionary to count each word. Print each word and its count on a separate line in the order the words first appeared.

# Input

# red blue red green blue red
# Output

# red = 3
# blue = 2
# green = 1

a=["red" ,"blue", "red" ,"green" ,"blue" ,"red"]

c={}
for i in range(len(a)):
    c[a[i]] = a.count(a[i])

for i,j in c.items():
    print(i,"=",j)