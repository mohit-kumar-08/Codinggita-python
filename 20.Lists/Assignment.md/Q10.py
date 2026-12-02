"""Add Several Items"""

len_of_list1 = int(input("Enter length of list: "))
list1 = input("Enter list: ").split()
len_of_list2 = int(input("Enter length of list: "))
list2 = input("Enter list: ").split()
list1.extend(list2)
print(list1)
