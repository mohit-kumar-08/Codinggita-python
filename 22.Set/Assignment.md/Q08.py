"""Given two sets, print the difference of the first set minus the second set."""

set1 = set(map(int, input("Enter first set: ").split()))
set2 = set(map(int, input("Enter second set: ").split()))
print(set1 - set2)
