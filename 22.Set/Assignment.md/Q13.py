"""Given two groups of participants, print the number of unique participants who appear in either group."""


set1 = set(input("Enter first set: ").split())
set2 = set(input("Enter second set: ").split())
print(len(set1 | set2))
