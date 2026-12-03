"""Given three sets, print the values that appear in exactly two of the sets. Each input set contains unique values."""


set1 = set(map(int, input("Enter first set: ").split()))
set2 = set(map(int, input("Enter second set: ").split()))
set3 = set(map(int, input("Enter third set: ").split()))

result = set()

for num in set1 | set2 | set3:
    count = 0
    if num in set1:
        count += 1
    if num in set2:
        count += 1
    if num in set3:
        count += 1
    if count == 2:
        result.add(num)
else:
    print(result)
