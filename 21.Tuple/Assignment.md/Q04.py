"""Given a tuple of fruits and a fruit name, print True if the fruit is in the tuple; otherwise print False."""

tuple1 = tuple(input("Enter tuple: ").split())
fruit = input("Enter the fruit: ")
print(fruit in tuple1)
