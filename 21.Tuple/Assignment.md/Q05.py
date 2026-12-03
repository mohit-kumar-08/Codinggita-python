"""Given a tuple of six numbers, print the elements from index 1 up to, but not including, index 4."""

tuple1 = tuple(map(int, input("Enter tuple: ").split()))
print(tuple1[1 : 4])
