# 27. Update stock
# Read space-separated product names on the first line and their stock quantities on the second. Store each name and its corresponding integer value in a dictionary. The third line contains an existing product name and the quantity received. Add it to the current stock and print the updated quantity for that product.

# Input

# pen pencil eraser
# 8 12 5
# pencil 6
# Output

# pencil = 18

a = ["pen ", "pencil", "eraser"]
b = [8, 12, 5]

c = {}

for i in range(len(a)):
    c[a[i]] = b[i]


pencil=6

c["pencil"]+=pencil
print(c)
