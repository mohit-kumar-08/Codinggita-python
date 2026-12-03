"""Given two sets, print the values that are in the first set but not the second, followed by the values in the second set but not the first. Print each set on its own line."""


set1 = set(map(int, input("Enter first set: ").split()))
set2 = set(map(int, input("Enter second set: ").split()))
print(set1 - set2)
print(set2 - set1)
