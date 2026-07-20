
class Student:
    def __init__(self, name, roll_number, grade):
        self.name = name
        self.roll_number = roll_number
        self.grade = grade

    def display(self):
        print(f"Name: {self.name}")
        print(f"Roll Number: {self.roll_number}")
        print(f"Grade: {self.grade}")
        print("-" * 30)


class StudentManagementSystem:
    def __init__(self):
        self.students = []

    def add_student(self):
        name = input("Enter student name: ")

        try:
            roll_number = int(input("Enter roll number: "))
        except ValueError:
            print("Roll number must be an integer!")
            return

        for student in self.students:
            if student.roll_number == roll_number:
                print("This roll number already exists!")
                return

        grade = input("Enter grade (A-F): ").upper()

        if grade not in ["A", "B", "C", "D", "E", "F"]:
            print("Invalid grade!")
            return

        student = Student(name, roll_number, grade)
        self.students.append(student)

        print("Student added successfully!")

    def show_students(self):
        if not self.students:
            print("No students found.")
            return

        for student in self.students:
            student.display()

    def search_student(self):
        try:
            roll_number = int(input("Enter roll number: "))
        except ValueError:
            print("Invalid roll number!")
            return

        for student in self.students:
            if student.roll_number == roll_number:
                student.display()
                return

        print("Student not found.")

    def update_grade(self):
        try:
            roll_number = int(input("Enter student's roll number: "))
        except ValueError:
            print("Invalid roll number!")
            return

        for student in self.students:
            if student.roll_number == roll_number:
                grade = input("Enter new grade (A-F): ").upper()

                if grade not in ["A", "B", "C", "D", "E", "F"]:
                    print("Invalid grade!")
                    return

                student.grade = grade
                print("Grade updated successfully!")
                return

        print("Student not found.")


system = StudentManagementSystem()

while True:
    print("\n===== Student Management System =====")
    print("1. Add Student")
    print("2. View All Students")
    print("3. Search Student by Roll Number")
    print("4. Update Student Grade")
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