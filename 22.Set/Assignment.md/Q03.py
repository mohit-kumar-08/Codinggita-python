"""Given a set and a value, add the value to the set and print the resulting set."""

set1 = set(map(int, input("Enter set: ").split()))
number = int(input("Enter number: "))
set1.add(number)
print(set1)
