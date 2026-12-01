"""Create two 2 × 2 matrices and add them using nested loops."""

matrix1 = [
    [10, 20],
    [30, 40]
]
matrix2 = [
    [50, 60],
    [70, 80]
]

for i in range(len(matrix1)):
    for j in range(len(matrix1[0])):
        print(matrix1[i][j] + matrix2[i][j], end = " ")
    else:
        print()
