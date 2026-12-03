"""Given a tuple of numbers and a target number, print how many times the target appears."""

tuple1 = tuple(map(int, input("Enter tuple: ").split()))
number = int(input("Enter number: "))
print(tuple1.count(number))
