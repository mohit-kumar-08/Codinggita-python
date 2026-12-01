"""Add an element using append(), insert(), and extend(). Observe the difference."""

list1 = [10, 20, 30]
print(list1)

print("----------------------")

list1.append([40, 50])
print(list1)

print("----------------------")

list1.insert(1, 15)
print(list1)

print("----------------------")

list1.extend([60, 70])
print(list1)
