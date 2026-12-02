"""Add Two Matrices"""

dimension_of_matrix = list(map(int, input("Enter sizes of list: ").split()))
matrix1 = []
for row in range(dimension_of_matrix[0]):
    for column in range(1):
        matrix1.append(list(map(int, input("Enter elements: ").split())))
matrix2 = []
for row in range(dimension_of_matrix[0]):
    for column in range(1):
        matrix2.append(list(map(int, input("Enter elements: ").split())))

result = [
    [0, 0],
    [0, 0]
]

for i in range(dimension_of_matrix[0]):
    for j in range(dimension_of_matrix[1]):
        result[i][j] = matrix1[i][j] + matrix2[i][j]
else:
    print(result)
