# 36. Check delivery times
# Store delivery times in minutes in a tuple. Print the shortest time and the number of deliveries that took that long.

# Input

# 32 25 29 25 31
# Output

# Shortest time = 25
# Deliveries = 2

a=(32 ,25 ,29 ,25 ,31)

print(min(a))
print(a.count(min(a)))