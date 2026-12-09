
# ==========================================
# DAY 7 - PYTHON OBJECT-ORIENTED PROGRAMMING
# ==========================================


# 1. CLASS, OBJECT, CONSTRUCTOR AND SELF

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


student1 = Student(101, "Pavan", 23, "Python")
student2 = Student(102, "Rahul", 22, "Java")

student1.display_details()
student2.display_details()


# 2. INSTANCE, CLASS AND STATIC METHODS

class Employee:
    company = "OpenAI"

    def __init__(self, name):
        self.name = name

    # Instance method
    def show_employee(self):
        print("Employee:", self.name)

    # Class method
    @classmethod
    def change_company(cls, new_company):
        cls.company = new_company

    # Static method
    @staticmethod
    def is_adult(age):
        return age >= 18


employee1 = Employee("Pavan")
employee1.show_employee()

Employee.change_company("Google")
print("Company:", Employee.company)

print("Is adult:", Employee.is_adult(23))


# 3. SINGLE INHERITANCE

class Vehicle:
    def move(self):
        print("Vehicle is moving")


class Car(Vehicle):
    def drive(self):
        print("Car is driving")


car = Car()
car.move()
car.drive()


# 4. MULTIPLE INHERITANCE

class Father:
    def father_property(self):
        print("Father's property")


class Mother:
    def mother_property(self):
        print("Mother's property")


class Child(Father, Mother):
    pass


child = Child()
child.father_property()
child.mother_property()


# 5. MULTILEVEL INHERITANCE

class Grandparent:
    def grandparent_method(self):
        print("Grandparent method")


class Parent(Grandparent):
    def parent_method(self):
        print("Parent method")


class Son(Parent):
    def son_method(self):
        print("Son method")


son = Son()
son.grandparent_method()
son.parent_method()
son.son_method()


# 6. HIERARCHICAL INHERITANCE

class Animal:
    def eat(self):
        print("Animal is eating")


class Dog(Animal):
    def bark(self):
        print("Dog is barking")


class Cat(Animal):
    def meow(self):
        print("Cat is meowing")


dog = Dog()
cat = Cat()

dog.eat()
dog.bark()

cat.eat()
cat.meow()


# 7. HYBRID INHERITANCE AND MRO

class Person:
    def show_person(self):
        print("Person")


class StudentRole(Person):
    def study(self):
        print("Studying")


class EmployeeRole(Person):
    def work(self):
        print("Working")


class Intern(StudentRole, EmployeeRole):
    pass


intern = Intern()
intern.show_person()
intern.study()
intern.work()

print(Intern.mro())


# 8. METHOD OVERRIDING

class AnimalSound:
    def sound(self):
        print("Animal makes a sound")


class DogSound(AnimalSound):
    def sound(self):
        print("Dog barks")


dog = DogSound()
dog.sound()


# 9. SUPER() FUNCTION

class Worker:
    def __init__(self, name):
        self.name = name

    def work(self):
        print(self.name, "is working")


class Developer(Worker):
    def work(self):
        super().work()
        print(self.name, "is writing code")


developer = Developer("Pavan")
developer.work()


# 10. POLYMORPHISM

class DogAnimal:
    def sound(self):
        print("Bark")


class CatAnimal:
    def sound(self):
        print("Meow")


class CowAnimal:
    def sound(self):
        print("Moo")


def make_sound(animal):
    animal.sound()


animals = [DogAnimal(), CatAnimal(), CowAnimal()]

for animal in animals:
    make_sound(animal)


# 11. ENCAPSULATION

class BankAccount:
    def __init__(self, balance):
        self.__balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount

    def show_balance(self):
        print("Balance:", self.__balance)


account = BankAccount(1000)
account.deposit(500)
account.show_balance()


# 12. ABSTRACTION

from abc import ABC, abstractmethod


class Payment(ABC):

    @abstractmethod
    def pay(self, amount):
        pass


class UPIPayment(Payment):

    def pay(self, amount):
        print("Paid", amount, "using UPI")


payment = UPIPayment()
payment.pay(500)


# 13. BONUS - METHOD OVERLOADING
# Python does not support traditional
# signature-based method overloading.
# Default arguments are one alternative.

class Calculator:
    def add(self, a, b=0, c=0):
        return a + b + c


calc = Calculator()

print(calc.add(10))
print(calc.add(10, 20))
print(calc.add(10, 20, 30))


# Another alternative: *args

class FlexibleCalculator:
    def add(self, *args):
        return sum(args)


flexible_calc = FlexibleCalculator()

print(flexible_calc.add(10, 20))
print(flexible_calc.add(10, 20, 30))


# 14. BONUS - INTERFACE-LIKE ABC

class PaymentInterface(ABC):

    @abstractmethod
    def pay(self, amount):
        pass


class CardPayment(PaymentInterface):

    def pay(self, amount):
        print("Paid", amount, "using Card")


class UPI(PaymentInterface):

    def pay(self, amount):
        print("Paid", amount, "using UPI")


card = CardPayment()
upi = UPI()

card.pay(1000)
upi.pay(500)


# ==========================================
# 15. MINI PROJECT
# STUDENT MANAGEMENT SYSTEM
# ==========================================

class StudentRecord:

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


students = []


# ADD STUDENT

def add_student():

    student_id = int(input("Enter Student ID: "))

    # Prevent duplicate IDs
    for student in students:
        if student.student_id == student_id:
            print("Student ID already exists!")
            return

    name = input("Enter Student Name: ")
    age = int(input("Enter Student Age: "))
    course = input("Enter Student Course: ")

    student = StudentRecord(student_id, name, age, course)
    students.append(student)

    print("Student added successfully!")


# VIEW STUDENTS

def view_students():

    if len(students) == 0:
        print("No students found!")
    else:
        for student in students:
            student.display_details()
            print("--------------------")


# SEARCH STUDENT

def search_student():

    search_id = int(input("Enter Student ID to search: "))

    for student in students:
        if student.student_id == search_id:
            print("\nStudent Found!")
            student.display_details()
            return

    print("Student not found!")


# UPDATE STUDENT

def update_student():

    search_id = int(input("Enter Student ID to update: "))

    for student in students:
        if student.student_id == search_id:

            new_name = input("Enter new name: ")
            new_age = int(input("Enter new age: "))
            new_course = input("Enter new course: ")

            student.name = new_name
            student.age = new_age
            student.course = new_course

            print("Student updated successfully!")
            return

    print("Student not found!")


# DELETE STUDENT

def delete_student():

    search_id = int(input("Enter Student ID to delete: "))

    for student in students:
        if student.student_id == search_id:
            students.remove(student)
            print("Student deleted successfully!")
            return

    print("Student not found!")


# MAIN MENU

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
