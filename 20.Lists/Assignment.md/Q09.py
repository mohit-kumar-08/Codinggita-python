"""Add a New Item"""

len_of_list = int(input("Enter length of list: "))
list_of_numbers = list(map(int, input("Enter list: ").split()))
number = int(input("Enter new number: "))
list_of_numbers.append(number)
print(list_of_numbers)
