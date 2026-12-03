a=[1,2,3,4,5,6]

b=[]

for i in range(len(a)):
    if i%2!=0:
        b.append(a[i])
print(b)