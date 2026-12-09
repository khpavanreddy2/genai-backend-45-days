# Day 7 – Python Object-Oriented Programming (OOP)

## Overview
Today I completed Python Object-Oriented Programming fundamentals and built a Student Management System using Python classes and objects.

## 1. Topics Learned

### OOP Fundamentals
- What is Object-Oriented Programming?
- Classes and Objects
- Attributes and Methods
- `__init__()` constructor
- `self` keyword

### Types of Methods
- Instance Methods
- Class Methods (`@classmethod`)
- Static Methods (`@staticmethod`)

### Inheritance
- Single Inheritance
- Multiple Inheritance
- Multilevel Inheritance
- Hierarchical Inheritance
- Hybrid Inheritance
- Method Resolution Order (MRO)

### Other OOP Concepts
- Method Overriding
- `super()` function
- Polymorphism
- Encapsulation
- Abstraction
- Abstract Base Classes (`ABC`)
- `@abstractmethod`

## 2. Important Concepts and Examples

| Concept | Meaning |
|---|---|
| Class | Blueprint for creating objects |
| Object | Instance of a class |
| `self` | Refers to the current object |
| `__init__()` | Initializes object attributes |
| Inheritance | Reuses parent class functionality |
| Polymorphism | Same interface, different behaviours |
| Encapsulation | Groups data and methods and controls access by convention |
| Abstraction | Hides implementation details and exposes required behaviour |
| `super()` | Accesses the next implementation in the MRO |

## 3. Practical Project – Student Management System

**Project:** Student Management System

**Technologies:** Python, OOP, Lists, Functions, Loops, Conditional Statements

### Features Implemented
1. Add Student
2. View All Students
3. Search Student by ID
4. Update Student Details
5. Delete Student
6. Exit the Application

### Concepts Applied
- Created a `Student` class.
- Used `__init__()` to initialize student details.
- Created objects for individual students.
- Stored student objects in a list.
- Used functions to implement CRUD operations.
- Used a `while` loop to create a menu-driven interface.
- Used `if-elif-else` conditions to handle user choices.
- Used `break` to exit the application.

### Project Structure

```text
day7-oop/
│
├── notes.md
└── student_management.py
```

## 4. Important Python Syntax Practised

```python
# Constructor
def __init__(self, name):
    self.name = name

# Class method
@classmethod
def example(cls):
    pass

# Static method
@staticmethod
def example():
    pass

# Inheritance
class Child(Parent):
    pass

# Parent constructor using super()
super().__init__(name)

# Abstract method
from abc import ABC, abstractmethod

class Example(ABC):
    @abstractmethod
    def display(self):
        pass
```

## 5. Key Learnings

- Understood how classes and objects work.
- Learned how to initialize and access object attributes.
- Practised all major inheritance types.
- Understood method overriding and polymorphism.
- Learned encapsulation and abstraction.
- Built a complete menu-driven Student Management System.
- Applied OOP concepts in a practical Python project.

## 6. Completion Status

- [x] OOP Fundamentals
- [x] Classes and Objects
- [x] Constructors and self
- [x] Instance, Class and Static Methods
- [x] Inheritance and MRO
- [x] Method Overriding and super()
- [x] Polymorphism
- [x] Encapsulation
- [x] Abstraction
- [x] Student Management System
- [x] Tested all six menu operations
- [x] Completed OOP theory assessment

## 7. Day 7 Summary

**Status: COMPLETED**

Successfully completed Python OOP fundamentals and implemented a Student Management System with Add, View, Search, Update and Delete operations.

**Next:** Day 8 – Continue Python Foundations in the 45-Day GenAI Engineer Roadmap.
