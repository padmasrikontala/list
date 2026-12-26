matrix=[
    [1,2,3],
    [4,5,6],
    [7,8,9]
]
for col in range(3):
    largest=matrix[0][col]
    for row in range(3):
        if matrix[row][col] > largest:
            largest=matrix[row][col]
    print(largest)