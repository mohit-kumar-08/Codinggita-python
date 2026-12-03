"""Given a tuple of numbers and a value to find, print the index of the value's first occurrence."""

tuple1 = tuple(map(int, input("Enter tuple: ").split()))
number = int(input("Enter a number: "))
print(tuple1.index(number))
