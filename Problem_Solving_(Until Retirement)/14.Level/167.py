a=[4,45,5,6,3,34,2]
k=int(input("enter number: "))

count=0
for i in a:
    if i>=k:
        count+=1

print(count)