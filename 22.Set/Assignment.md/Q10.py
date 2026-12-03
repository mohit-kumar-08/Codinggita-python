"""Given a set and a list of values to remove, discard each value if present. Print the remaining set. Missing values must not cause an error."""

set1 = set(map(int, input("Enter set: ").split()))
list1 = list(map(int, input("Enter the list: ").split()))
for num in list1:
    set1.discard(num)
else:
    print(set1)
