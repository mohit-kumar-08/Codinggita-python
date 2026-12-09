"""Given a dictionary and a key that may be missing, print its value. If the key is missing, print Unknown."""

dict1 = {'name': 'Arun', 'age': 20}
print(dict1.get('city', "Unknown"))
