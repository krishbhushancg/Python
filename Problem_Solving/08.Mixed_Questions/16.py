# 16. Fastest lap
# Read a list of lap times in seconds. Print the fastest time and how many laps took that time.

# Input

# 58 54 56 54 60 54
# Output

# Fastest time = 54
# Count = 3

a=[58 ,54 ,56 ,54 ,60 ,54]

min=min(a)

print("fastets time",min)
print("count",a.count(min))