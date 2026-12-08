"""Given a dictionary of students and their marks, print the name and marks of the student with the highest marks. The highest score is unique."""


dict1 = {'Asha': 82, 'Ravi': 95, 'Mina': 88}
highest_score = 0
high_scoring_student = ""
for key in dict1:
    if dict1[key] > highest_score:
        highest_score = dict1[key]
        high_scoring_student = key
print(high_scoring_student, highest_score)
