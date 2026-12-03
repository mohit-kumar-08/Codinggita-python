"""Given two sets, print their intersection: values that appear in both sets."""

set1 = set(map(int, input("Enter first set: ").split()))
set2 = set(map(int, input("Enter second set: ").split()))
print(set1 & set2)
