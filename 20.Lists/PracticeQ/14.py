matrix1=[
    [1,2],
    [4,5]
]

matrix2=[
    [1,4],
    [7,8]
]

for i in range(len(matrix1)):
    for j in range(len(matrix2)):
        print(matrix1[i][j] + matrix2[i][j],end=" ")
    print()
