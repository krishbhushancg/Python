# 26. Check a product
# Read space-separated product names on the first line and their prices on the second. Store each name and its corresponding integer value in a dictionary. Read a product name on the third line. Print its price or Not found if it is missing.

# Input

# pen file bag
# 10 25 400
# book
# Output

# Not found

a = ["pen ", "file ", "bag"]
b = [10, 25, 400]

c = {}

for i in range(len(a)):
    c[a[i]] = b[i]

print(c)

d="book"

print(c.get(d,"not found"))