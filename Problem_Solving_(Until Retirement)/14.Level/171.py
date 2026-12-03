a=[1,4,2,2,4,4,4,8,2,8,9,7,3]

b=[]

for i in a:
    if i not in b:
        b.append(i)

print(b)