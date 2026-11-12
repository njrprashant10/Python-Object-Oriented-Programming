import json
from abc import ABC, abstractmethod
from pathlib import Path  #file handling 


database = "school_data.json"
data = {"students": [], "teachers": []}


if Path(database).exists():
    with open(database, 'r') as f:
        content = f.read()
        if content:
            data = json.loads(content)

def save():
    with open(database, "w") as f:
        json.dump(data,f,indent=4)


class Persons(ABC):

    @abstractmethod
    def get_roles(self):
        pass
   
   
    @abstractmethod
    def register(self):
        pass
   
   
    @abstractmethod
    def show_details(self):
        pass

    @staticmethod
    def validate_email(email):
        return "@" in email and "." in email


class Student(Persons):


    def get_roles(self):
        return "student"
    
    def register(self):
        name = input("Enter your name: ")
        age = int(input("Enter your age: "))
        email = input("Enter your email: ")
        roll_no = input("Enter your roll number: ")

        if not Persons.validate_email(email):
            print("Invalid email")
            return

        for i in data['students']:
            if i['roll_no']==roll_no:
                print("student already exist")
                return

        data['students'].append({
            "name": name,
            "age": age,
            "email": email,
            "roll_no": roll_no,
            "grades": {}
              })
        save()
        print(f" Student {name} registered")


        



    def show_details(self):
        roll_no = input("roll no: ")
        for s in data['students']:
             if s['roll_no']== roll_no:
                  grades = s['grades']
                  average = sum(grades.values()) / len(grades) if grades else 0

                  print(f"\n Name : {s['name']}")
                  print(f" Roll no: {s['roll_no']}")
                  print(f" Grades : {grades}")
                  print(f" Average : {average:.1f}")
                  return
             

    def add_grade(self):
        roll_no =input("Enter your roll number: ")
        subject = input("Enter your subject: ")
        marks = float(input("Enter your marks: "))

        for i in data['students']:
             if i["roll_no"] == roll_no:
                  i['grades'][subject] = marks
                  save()
                  print("Grade added successfully")
                  return
        print("Student not found")

class Teacher(Persons):
    def get_roles(self):
            return "Teacher"
    
    def register(self):
            name = input("Enter your name: ")
            age = int(input("Enter your age: "))
            email = input("Enter your email: ")
            subject = input("Enter your subject: ")
            emp_id = input("Enter your employee id number: ")

            if not Persons.validate_email(email):
                        print("Invalid email")
                        return
            for i in data['teachers']:
                        if i['emp_id']==emp_id:
                            print("teacher already exist")
                            return
            data['teachers'].append({
                        "name": name,
                        "age": age,
                        "email": email,
                        "subject": subject,
                        "emp_id": emp_id
                        
                          })
            save()
            print(f"Teacher {name} registered")

    def show_details(self):
        emp_id = input("Employee ID: ")

        for t in data['teachers']:
             if t["emp_id"]== emp_id:
                  print(f"\n Name : {t['name']}")
                  print(f"\n Subject : {t['subject']}")
                  print(f"\n Employee ID : {t['emp_id']}")
                  return
        print("Teacher not found")

                         

stud = Student()
teach = Teacher()



print("press 1 to register a student")
print("press 2 to register a teacher")
print("press 3 to add a grade")
print("press 4 to show a student details")
print("press 5 to show a teacher details")


choice = int(input("Please tell your choice: ")) 

if choice ==1:
    stud.register()
elif choice==2:
    teach.register()
elif choice==3:
     stud.add_grade()
elif choice ==4:
     stud.show_details()
elif choice ==5:
     teach.show_details()

