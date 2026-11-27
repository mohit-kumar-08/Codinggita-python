"""to create a function with a global variable, school"""

school = input("Enter your school name: ")

def student_info():
    global school
    return f"Your school name is {school}"

print(student_info())
