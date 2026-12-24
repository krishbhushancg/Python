# 15. Best jump
# Read a list of jump distances in centimetres. Print the longest distance and how many jumps reached it.

# Input

# 145 160 155 160 148
# Output

# Longest jump = 160
# Count = 2


a=[145 ,160 ,155 ,160 ,148]

max=max(a)

print("longest jump:",max)
print("count:",a.count(max))
