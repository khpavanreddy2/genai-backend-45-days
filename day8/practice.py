"""
Day 8 – Python practice
Topics: exceptions, modules, file handling, JSON, and CSV.

Run individual functions as needed. Files created by these examples
will be placed in the current working directory.
"""

def exception_handling():
    try:
        num1 = int(input("Enter first number: "))
        num2 = int(input("Enter second number: "))
        result = num1 / num2
    except ValueError:
        print("Please enter valid numbers.")
    except ZeroDivisionError:
        print("Cannot divide by zero.")
    else:
        print("Result:", result)
    finally:
        print("Program completed.")


def modules_example():
    import math
    import random
    print("Square root:", math.sqrt(25))
    print("Random number:", random.randint(1, 100))


def file_handling_example():
    with open("practice.txt", "w") as file:
        file.write("I am learning Python for GenAI")

    with open("practice.txt", "a") as file:
        file.write(" and building AI applications.")

    with open("practice.txt", "r") as file:
        print(file.read())


def json_example():
    import json

    student = {
        "name": "Pavan",
        "age": 23,
        "course": "Generative AI",
        "skills": ["Python", "SQL", "LLM"]
    }

    json_text = json.dumps(student, indent=4)
    print(json_text)

    student_dict = json.loads(json_text)
    print("Name:", student_dict["name"])

    with open("student.json", "w") as file:
        json.dump(student, file, indent=4)

    with open("student.json", "r") as file:
        loaded_student = json.load(file)
    print("Loaded student:", loaded_student)


def csv_example():
    import csv

    with open("employees.csv", "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["name", "age", "role"])
        writer.writerow(["Rahul", 25, "Developer"])
        writer.writerow(["Priya", 24, "Tester"])
        writer.writerow(["Kiran", 26, "AI Engineer"])

    with open("employees.csv", "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Pavan", 23, "AI Engineer"])

    print("All employee rows:")
    with open("employees.csv", "r", newline="") as file:
        reader = csv.reader(file)
        for row in reader:
            print(row)

    print("AI Engineers:")
    with open("employees.csv", "r", newline="") as file:
        reader = csv.DictReader(file)
        for row in reader:
            if row["role"] == "AI Engineer":
                print(row["name"])

    total_employees = 0
    ai_engineers = 0
    with open("employees.csv", "r", newline="") as file:
        reader = csv.DictReader(file)
        for row in reader:
            total_employees += 1
            if row["role"] == "AI Engineer":
                ai_engineers += 1

    print("Total employees:", total_employees)
    print("AI Engineers:", ai_engineers)


if __name__ == "__main__":
    print("Day 8 practice file. Uncomment a function call to run a section.")
    # exception_handling()
    # modules_example()
    # file_handling_example()
    # json_example()
    # csv_example()
