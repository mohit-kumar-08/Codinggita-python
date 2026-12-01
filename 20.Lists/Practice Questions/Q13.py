"""Create a 2 × 2 matrix and calculate the sum of all its elements."""

matrix = [
    [10, 20],
    [50, 60]
]
total = 0
for i in range(len(matrix)):
    for j in range(len(matrix[0])):
        total += matrix[i][j]
else:
    print(total)
