class Student:
    def __init__(self, student_id, name, department):
        self.student_id = student_id
        self.name = name
        self.department = department

    def display(self):
        print(f"{self.student_id}: {self.name} - {self.department}")


class StudentSystem:
    def __init__(self):
        self.students = []

    def addStudent(self, student_id, name, department):
        student = Student(student_id, name, department)
        self.students.append(student)
        print("Student added successfully")

    def viewStudents(self):
        if not self.students:
            print("No students registered")
            return

        for student in self.students:
            student.display()

    def searchStudent(self, name):
        for student in self.students:
            if student.name.lower() == name.lower():
                student.display()
                return

        print("Student not found")

# Main program
system = StudentSystem()

while True:
    print("----- Student Management System -----")
    print("Press 1 to Add Student")
    print("Press 2 to View Students")
    print("Press 3 to Search Student")
    print("Press 4 to Exit")

    choice = input("Enter an option: ")

    if choice == "1":
        student_id = input("Enter student ID: ")
        name = input("Enter student name: ")
        department = input("Enter student department: ")
        system.addStudent(student_id, name, department)

    elif choice == "2":
        system.viewStudents()

    elif choice == "3":
        name = input("Enter student name to search: ")
        system.searchStudent(name)

    elif choice == "4":
        print("Goodbye!")
        break

    else:
        print("Invalid choice. Please try again.")