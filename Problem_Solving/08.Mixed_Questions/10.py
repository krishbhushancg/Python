# 10. Count even and odd numbers
# Read a list of integers. Count even and odd values separately. Zero is even.

# Input

# 0 3 8 5 10 12
# Output

# Even = 4
# Odd = 2

a=[0,3,8,5,10,12]

count=0
count1=0
for i in a:
    if i%2==0:
        count+=1
    else:
        count1+=1
        
print("even",count)
print("odd",count1)