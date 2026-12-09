
class Student:

    def __init__(self, student_id, name, age, course):
        self.student_id = student_id
        self.name = name
        self.age = age
        self.course = course

    def display_details(self):
        print("Student ID:", self.student_id)
        print("Name:", self.name)
        print("Age:", self.age)
        print("Course:", self.course)


# Empty list
students = []


def add_student():

    student_id = int(input("Enter Student ID: "))
    name = input("Enter Student Name: ")
    age = int(input("Enter Student Age: "))
    course = input("Enter Student Course: ")

    student = Student(student_id, name, age, course)

    students.append(student)

    print("Student added successfully!")


# Display all students
def view_students():
    if len(students) == 0:
        print("No students found!")
    else:
        for student in students:
            student.display_details()
            print("--------------------")


#Search Student by ID

def search_student():
    search_id = int(input("Enter Student ID to search: "))

    for student in students:
        if student.student_id == search_id:
            print("\nStudent Found!")
            student.display_details()
            return

    print("Student not found!")


#Update Student Details

def update_student():
    search_id = int(input("Enter the student ID you want to update: "))

    for student in students:
        if student.student_id == search_id:

            new_name = input("Enter the new name: ")
            new_age = int(input("Enter the new age: "))
            new_course = input("Enter the new course: ")

            student.name = new_name
            student.age = new_age
            student.course = new_course

            print("Student updated successfully!")
            return

    print("Student not found!")


#Deleate function
def delete_student():
    search_id = int(input("Enter the Student ID to delete: "))

    for student in students:
        if student.student_id == search_id:
            students.remove(student)
            print("Student deleted successfully!")
            return

    print("Student not found!")



while True:
    print("\n===== STUDENT MANAGEMENT SYSTEM =====")
    print("1. Add Student")
    print("2. View All Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        view_students()

    elif choice == "3":
        search_student()

    elif choice == "4":
        update_student()

    elif choice == "5":
        delete_student()

    elif choice == "6":
        print("Thank you for using Student Management System!")
        break

    else:
        print("Invalid choice! Please try again.")
