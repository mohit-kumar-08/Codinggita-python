"""Sum Each Matrix Row"""

dimension_of_matrix = list(map(int, input("Enter sizes of list: ").split()))
matrix = []
for row in range(dimension_of_matrix[0]):
    for column in range(1):
        matrix.append(list(map(int, input("Enter numbers: ").split())))

for i in range(dimension_of_matrix[0]):
    total = 0
    for j in range(dimension_of_matrix[1]):
        total += matrix[i][j]
    else:
        print(total)
