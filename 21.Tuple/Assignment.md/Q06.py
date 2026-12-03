"""Given two tuples, join them in order and print the resulting tuple."""

tuple1 = tuple(map(int, input("Enter tuple 1: ").split()))
tuple2 = tuple(map(int, input("Enter tuple 2: ").split()))
new_tuple = tuple1 + tuple2
print(new_tuple)
