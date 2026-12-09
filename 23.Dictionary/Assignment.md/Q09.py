"""Given two dictionaries, combine them and print the result. If a key appears in both, use the value from the second dictionary."""

dict1 = {'a': 1, 'b': 2}
dict2 = {'b': 5, 'c': 3}
result = dict1
for key in dict2:
    result[key] = dict2[key]
print(result)
