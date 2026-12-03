"""Given a set of required skills and a set of a candidate's skills, print the missing required skills. Print an empty set if none are missing."""


set1 = set(input("Enter first set: ").split())
set2 = set(input("Enter second set: ").split())
print(set1 - set2)
