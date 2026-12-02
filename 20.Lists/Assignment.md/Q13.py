"""Read a Nested List"""

dimension_of_matrix = list(map(int, input("Enter sizes of list: ").split()))
matrix = []
for row in range(dimension_of_matrix[0]):
    for column in range(1):
        matrix.append(list(map(int, input("Enter numbers: ").split())))
print(matrix[1][0])
