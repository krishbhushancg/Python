# Sets
# 17. Remove repeated numbers
# Read integers into a set. Print the distinct numbers in ascending order, separated by spaces.

# Input

# 9 3 9 1 3 5
# Output

# 1 3 5 9


a=[9 ,3 ,9 ,1 ,3 ,5]

a=set(a)
for i in a:
    print(i,end="")