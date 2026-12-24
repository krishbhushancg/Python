# 18. Count different cities
# Read a line of single-word city names. Use a set to count different cities. The same city always has the same spelling and case.

# Input

# Pune Surat Pune Kalol Surat
# Output

# Cities = 3

a=["Pune", "Surat", "Pune" ,"Kalol", "Surat"]

a=set(a)

print("count",len(a))