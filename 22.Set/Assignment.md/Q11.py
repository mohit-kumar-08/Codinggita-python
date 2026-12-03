"""Given two sets of student IDs, print the number of IDs that are in both sets."""

set1 = set(map(int, input("Enter first set: ").split()))
set2 = set(map(int, input("Enter second set: ").split()))
print(len(set1 & set2))
