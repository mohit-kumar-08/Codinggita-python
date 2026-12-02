"""First and Last Item"""


list1 = []
len_of_list = int(input("Enter length of list: "))
for i in range(len_of_list):
    list1.append(i)

print("First:", list1[0])
print("Last:", list1[-1])
