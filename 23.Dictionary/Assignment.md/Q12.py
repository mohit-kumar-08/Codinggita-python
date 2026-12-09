"""Given a dictionary of students with nested dictionaries of subject marks, print the named student's mark in the requested subject."""

dict1 = {'Asha': {'Math': 90, 'Science': 85}, 'Ravi': {'Math': 78, 'Science': 92}}
required_name = input("Enter student name: ")
required_subject = input("Enter student subject: ")

for name in dict1:
    if name == required_name:
        for subject in dict1[name]:
            if subject == required_subject:
                print(dict1[name][subject])
