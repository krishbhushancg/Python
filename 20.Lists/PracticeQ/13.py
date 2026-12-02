matrix=[
    [1,2],
    [4,5]
]

sum=0
for i in range(len(matrix)):
    for j in range(len(matrix[i])):
        sum+=matrix[i][j]

print(sum)        