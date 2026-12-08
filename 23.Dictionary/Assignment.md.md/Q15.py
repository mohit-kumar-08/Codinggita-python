"""Given a dictionary of departments and employee lists, print each employee with their department. Print one employee: department pair per line, sorting lines alphabetically by employee name."""

dict1 = {'Sales': ['Asha', 'Ravi'], 'Tech': ['Mina', 'Ravi']}
for key in dict1:
    print(key, dict1[key])
    