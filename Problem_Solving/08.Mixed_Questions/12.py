# 12. Find the temperature range
# Read a list of integer temperatures. Print the highest and lowest temperatures, then their difference.

# Input

# -3 4 0 9 -1
# Output

# Highest = 9
# Lowest = -3
# Difference = 12

a=[-3 ,4 ,0 ,9 ,-1]

max=max(a)
min=min(a)
diff=(max-min)

print(max,min,diff)