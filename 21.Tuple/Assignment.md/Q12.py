"""Given a tuple of numbers, unpack the first value, the middle values, and the last value. Print them on separate lines. The middle values must be printed as a list."""

tuple1 = tuple(map(int, input("Enter tuple: ").split()))
a, *b, c = tuple1
print(a)
print(b)
print(c)
