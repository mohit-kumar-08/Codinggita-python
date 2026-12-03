"""Given a tuple of numbers, print a new tuple with its elements in reverse order using slicing."""

tuple1 = tuple(map(int, input("Enter tuple: ").split()))
print(tuple1[::-1])
