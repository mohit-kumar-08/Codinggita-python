"""Given two sets, print their symmetric difference: values that appear in exactly one of the sets."""

set1 = set(map(int, input("Enter first set: ").split()))
set2 = set(map(int, input("Enter second set: ").split()))
print((set1 | set2) - (set1 & set2))
