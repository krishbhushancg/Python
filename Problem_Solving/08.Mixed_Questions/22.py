# 22. Combine two guest lists
# Read two lines of guest IDs. Use sets to count how many different guests appear on either or both lists.

# Input

# 11 12 13 12
# 13 14 15
# Output

# Guests = 5


a={11,12,13,12}
b={13,14,15}

print("guests",len(a.union(b)))