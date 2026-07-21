import json
import os


class Student:
    def __init__(self, name, roll_number, grade):
        self.name = name
        self.roll_number = roll_number
        self.grade = grade

    def to_dict(self):
        return {
            "name": self.name,
            "roll_number": self.roll_number,
            "grade": self.grade
        }

    def display(self):
        print(f"Name: {self.name}")
        print(f"Roll Number: {self.roll_number}")
        print(f"Grade: {self.grade}")
        print("-" * 30)

class StudentManagementSystem:

    def __init__(self):
        self.file_name = "students.json"
        self.students = []
        self.load_students()

    def load_students(self):
        if os.path.exists(self.file_name):
            with open(self.file_name, "r") as file:
                data = json.load(file)

                for student in data:
                    self.students.append(
                        Student(
                            student["name"],
                            student["roll_number"],
                            student["grade"]
                        )
                    )

    def save_students(self):
        data = []

        for student in self.students:
            data.append(student.to_dict())

        with open(self.file_name, "w") as file:
            json.dump(data, file, indent=4)

    def add_student(self):

        name = input("Enter student name: ")

        try:
            roll_number = int(input("Enter roll number: "))
        except ValueError:
            print("Invalid roll number!")
            return

        for student in self.students:
            if student.roll_number == roll_number:
                print("Roll number already exists!")
                return

        grade = input("Enter grade (A-F): ").upper()

        if grade not in ["A", "B", "C", "D", "E", "F"]:
            print("Invalid grade!")
            return

        self.students.append(Student(name, roll_number, grade))
        self.save_students()

        print("Student added successfully!")

    def show_students(self):

        if len(self.students) == 0:
            print("No students found.")
            return

        for student in self.students:
            student.display()

    def search_student(self):

        try:
            roll = int(input("Enter roll number: "))
        except ValueError:
            print("Invalid roll number!")
            return

        for student in self.students:
            if student.roll_number == roll:
                student.display()
                return

        print("Student not found.")

    def update_grade(self):

        try:
            roll = int(input("Enter roll number: "))
        except ValueError:
            print("Invalid roll number!")
            return

        for student in self.students:

            if student.roll_number == roll:

                grade = input("Enter new grade: ").upper()

                if grade not in ["A", "B", "C", "D", "E", "F"]:
                    print("Invalid grade!")
                    return

                student.grade = grade
                self.save_students()

                print("Grade updated successfully!")
                return

        print("Student not found.")


system = StudentManagementSystem()

while True:

    print("\n===== Student Management System =====")
    print("1. Add Student")
    print("2. View All Students")
    print("3. Search Student")
    print("4. Update Grade")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        system.add_student()

    elif choice == "2":
        system.show_students()

    elif choice == "3":
        system.search_student()

    elif choice == "4":
        system.update_grade()

    elif choice == "5":
        print("Program terminated.")
        break

    else:
        print("Invalid choice!")