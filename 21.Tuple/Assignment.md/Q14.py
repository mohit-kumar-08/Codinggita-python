"""Given a tuple of numbers, create and print a new tuple with the value 25 added to its end. Do not change the original tuple in place."""

tuple1 = tuple(map(int, input("Enter tuple: ").split()))
new_tuple = tuple1 + (25,)
print(new_tuple)
