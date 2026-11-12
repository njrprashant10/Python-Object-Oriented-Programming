class Student:
    all_students = []
    def __init__(self, name, roll_no, marks):
        self.name = name
        self.roll_no = roll_no
        self.marks = marks 

    def update_marks(self, new_marks):
        self.marks = new_marks

    def show_details(self):
        print(f"Name:{self.name} | Roll Number: {self.roll_no} | Marks: {self.marks}")


    @classmethod
    def find_student_by_roll(cls, roll):
        for student in cls.all_students:
            if student.roll_no == roll:
                return student
        return None
    

    @classmethod
    def add_students(cls):
        name = input("Enter student name:")
        roll = input("Enter student roll number:")
        marks = int(input("Enter student marks:"))

        student = cls(name, roll, marks)
        cls.all_students.append(student)
        print(f"Student {name} added successfully!")

    @classmethod
    def update_student_marks(cls):
        roll = input("Enter student roll number to update marks:")
        student = cls.find_student_by_roll(roll)
        if student:
            new_marks = int(input("Enter new marks:"))
            student.update_marks(new_marks)
        else:
            print("Student not found!")
@classmethod
def show_all_students(cls):
    if not cls.all_students:
        print("No students found")
        return
    for student in cls.all_students:
        student.show_details()



def menu():
        while True:
            print("\n============Student Management System=============")
            print("1. Add Student")
            print("2. Update Marks")
            print("3.Show all student")
            print("4. Exit")

            choice = input("Enter your option (1-4)")
            if choice=='1':
                Student.add_students()
            elif choice=='2':
                Student.update_student_marks()
            elif choice=='3':
                Student.show_all_students()
            elif choice=='4':
                print("Exiting student management system.")
                break
            else:
                print("Please try again")

if __name__ == "__main__":
    menu()

