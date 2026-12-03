"""Given a set and a value, remove the value if it is present. Print the resulting set. The value is guaranteed to be present."""

set1 = set(map(int, input("Enter set: ").split()))
number = int(input("Enter number: "))
set1.discard(number)
print(set1)
