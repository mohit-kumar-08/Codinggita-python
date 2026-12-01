"""Traverse a 2D list using nested loops and print it in row-and-column format."""

matrix = [
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90]
]
for i in range(len(matrix)):
    for j in range(len(matrix[0])):
        print(matrix[i][j], end = " ")
    else:
        print()
