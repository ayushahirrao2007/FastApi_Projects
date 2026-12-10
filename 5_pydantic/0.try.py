# Pydantic is a Python library used for data validation and settings management 
# using standard Python type annotations.

from pydantic import BaseModel

class student_validation(BaseModel):
    name : str
    age : int


all_student = []
def insert_student(student: student_validation):

    store_student = {
        'age' : student.age,
        'name' : student.name
    } 

    all_student.append(store_student)
    print('student inserted sucessfully!!!')


def show_students(choice_name):
    for n in all_student:
        if n['name'] == choice_name:
            print('student is found!!')
            print(f'name is {choice_name}, {n['age']}')
    if choice_name in all_student:
        print(choice_name,  all_student[age][choice_name])

# student = student_validation(name='ayush', age=18)
# insert_student(student)


while True:
    choice = int(input('enter 1 to insert the student 2 to exit'))
    if choice == 1:
        name = input('enter the name: ')
        age = input('enter the age: ')

        student = student_validation(name=name, age=age)
        insert_student(student)

        choice = int(input(('press 1 to see the student 2 for continue: ')))
        if choice == 1:
            choice_name = input('enter the name of the student that you want to see: ')
            show_students(choice_name)
    else:
        break
