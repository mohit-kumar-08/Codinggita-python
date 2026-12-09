"""Given a dictionary mapping names to unique ID numbers, create and print a new dictionary mapping each ID number to its name."""

dict1 = {'Asha': 101, 'Ravi': 102, 'Mina': 103}
reverse_dict = {}
for key in dict1:
    reverse_dict[dict1[key]] = key
print(reverse_dict)
