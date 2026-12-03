"""Given a tuple of a person's name, age, and city, unpack the values and print each on a separate line in that order."""

tuple1 = tuple(input("Enter tuple: ").split())
name, age, city = tuple1
print(name)
print(age)
print(city)
