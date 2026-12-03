"""Given a tuple of numbers, print the smallest, largest, and sum of its values, each on a separate line."""

tuple1 = tuple(map(int, input("Enter tuple: ").split()))
print(min(tuple1))
print(max(tuple1))
print(sum(tuple1))
