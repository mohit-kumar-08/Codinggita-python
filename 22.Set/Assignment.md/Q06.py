"""Given two sets, print their union: all values that appear in either set."""

set1 = set(map(int, input("Enter first set: ").split()))
set2 = set(map(int, input("Enter second set: ").split()))
print(set1 | set2)
