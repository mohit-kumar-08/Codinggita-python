"""Update a List Item"""

len_of_list = int(input("Enter length of list: "))
list_of_score = list(map(int, input("Enter list: ").split()))
position = int(input("Enter the position of score: "))
score = int(input("Enter new score: "))
list_of_score[position] = score
print(list_of_score)
