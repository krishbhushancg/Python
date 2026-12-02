m1=[
    [1,2],
    [3,4]
]
m2=[
    [5,6],
    [7,8]
]

for i in range(len(m1)):
    for j in range(len(m2)):
        print(m1[i][j]+m2[i][j],end=" ")
    print()