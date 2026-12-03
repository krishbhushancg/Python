a=[1, -2, 3, -4, 0] 

for i in a:
    if i>=0:
        a.remove(i)
        a.append(i)

print(a)