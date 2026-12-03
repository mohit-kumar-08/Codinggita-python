"""Given a set and a value, print True if the value is in the set; otherwise print False."""


set1 = set(map(int, input("Enter set: ").split()))
number = int(input("Enter number: "))
print(number in set1)
