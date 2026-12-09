"""Given a dictionary of departments and employee lists, print each employee with their department. Print one employee: department pair per line, sorting lines alphabetically by employee name."""

dict1 = {'Sales': ['Asha', 'Ravi'], 'Tech': ['Mina', 'Ravi']}
result = {}
for key in dict1:
    for name in dict1[key]:
        if name in result:
            result[name] += ", " + key
        else:
            result[name] = key

print(result)

for key in result:
    print(key + ":", result[key])
