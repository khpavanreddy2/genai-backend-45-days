# Day 8 – Python Exceptions, Modules, File Handling, JSON and CSV

## Learning status
Day 8 learning and revision completed.

## 1. Exception handling
Exception handling lets a program respond to runtime errors instead of stopping unexpectedly.

- `try`: contains code that might raise an exception.
- `except`: handles a matching exception.
- `else`: runs when `try` completes without an exception.
- `finally`: runs whether an exception occurred or not.

```python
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
```

Common exceptions covered: `ValueError`, `ZeroDivisionError`, and `FileNotFoundError`.

## 2. Modules and imports
A module is a Python file or library containing reusable code.

```python
import math
import math as m
from math import sqrt
import random

print(math.sqrt(25))
print(random.randint(1, 100))
```

`random.randint(a, b)` returns a random integer including both endpoints.

## 3. File handling
Prefer `with open(...)` because it automatically closes the file when the block ends.

| Mode | Purpose |
|---|---|
| `r` | Read an existing file |
| `w` | Write; creates a file or overwrites existing content |
| `a` | Append to the end; creates the file if needed |
| `x` | Create a new file; raises an error if it already exists |

```python
with open("notes.txt", "w") as file:
    file.write("Python is important for AI Engineers")

with open("notes.txt", "a") as file:
    file.write(" I am learning Generative AI.")

with open("notes.txt", "r") as file:
    content = file.read()
    print(content)
```

File methods: `write()` writes text, `read()` reads all remaining content, `readline()` reads one line, and `readlines()` returns remaining lines as a list.

## 4. JSON
JSON (JavaScript Object Notation) is a text format commonly used to exchange structured data.

| Function | Conversion |
|---|---|
| `json.dumps()` | Python object → JSON string |
| `json.loads()` | JSON string → Python object |
| `json.dump()` | Python object → JSON file |
| `json.load()` | JSON file → Python object |

```python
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
print(student_dict["name"])
```

Write and read a JSON file:

```python
with open("student.json", "w") as file:
    json.dump(student, file, indent=4)

with open("student.json", "r") as file:
    loaded_student = json.load(file)
```

Important: `json.loads()` expects a JSON string, not an already-created Python dictionary.

## 5. CSV
CSV (Comma-Separated Values) stores tabular data as rows and columns.

Example `students.csv`:

```csv
name,age,course
Rahul,22,Python
Pavan,23,Generative AI
Priya,21,Machine Learning
```

### Read with csv.reader()
```python
import csv

with open("students.csv", "r", newline="") as file:
    reader = csv.reader(file)
    for row in reader:
        print(row)
```
`csv.reader()` returns each row as a list. Access columns with `row[0]`, `row[1]`, and so on. Use `next(reader)` to skip the header.

### Write and append
```python
with open("employees.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["name", "age", "role"])
    writer.writerow(["Rahul", 25, "Developer"])
    writer.writerow(["Priya", 24, "Tester"])

with open("employees.csv", "a", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["Pavan", 23, "AI Engineer"])
```
`writerow()` writes one row; `writerows()` writes multiple rows. Use `newline=""` when opening CSV files to avoid unwanted blank lines.

### Read with csv.DictReader()
```python
with open("employees.csv", "r", newline="") as file:
    reader = csv.DictReader(file)
    for row in reader:
        if row["role"] == "AI Engineer":
            print(row["name"])
```
`DictReader` returns each row as a dictionary keyed by the header names. CSV values are strings, so convert numeric values before comparisons:

```python
if int(row["age"]) > 24:
    print(row["name"])
```

## 6. Important comparisons

| Topic | Option 1 | Option 2 |
|---|---|---|
| CSV reading | `reader()`: row is a list | `DictReader()`: row is a dictionary |
| JSON conversion | `dumps()`: object to string | `loads()`: string to object |
| JSON files | `dump()`: object to file | `load()`: file to object |

JSON can represent nested objects and lists; CSV is designed for tabular rows and columns.

## 7. Common mistakes and reminders
1. `json.loads()` takes a JSON string; `json.load()` takes an opened file.
2. `json.dumps()` returns a string; `json.dump()` writes JSON to a file.
3. CSV values are strings; use `int()` or `float()` for numeric operations.
4. Mode `w` overwrites an existing file. Use `a` to append.
5. Check the working directory or file path if `FileNotFoundError` occurs.
6. Use `with open(...)` so the file closes automatically.
7. Use `newline=""` when opening CSV files.

## 8. Interview questions and answers

**Q1. What is exception handling?** A way to handle runtime errors so a program can respond gracefully rather than terminate unexpectedly.

**Q2. What is the purpose of try and except?** `try` contains code that may raise an exception; `except` handles a matching exception.

**Q3. What does else do in exception handling?** It runs only when the `try` block completes without an exception.

**Q4. Why use finally?** It runs whether or not an exception occurs and is often used for cleanup.

**Q5. What is a module?** A reusable Python file or library that provides functions, classes, or variables.

**Q6. Difference between r, w, and a?** `r` reads, `w` writes and overwrites, and `a` appends to the end.

**Q7. Why use with open()?** It automatically closes the file when the block exits, including when an error occurs.

**Q8. What is JSON?** A text-based format for representing and exchanging structured data.

**Q9. Difference between json.dumps() and json.dump()?** `dumps()` returns a JSON string; `dump()` writes JSON data to a file-like object.

**Q10. Difference between json.loads() and json.load()?** `loads()` parses a JSON string; `load()` reads and parses JSON from a file-like object.

**Q11. What is CSV?** A text format for storing tabular data, usually with values separated by commas.

**Q12. Difference between csv.reader() and csv.DictReader()?** `reader()` returns rows as lists; `DictReader()` returns dictionaries keyed by header names.

**Q13. What does writerow() do?** It writes one row to a CSV file.

**Q14. Why use newline="" with CSV files?** It helps prevent extra blank lines caused by platform-specific newline translation.

**Q15. Why convert a CSV age field to int?** CSV values are strings, so conversion is needed for numeric comparisons.

## 9. Revision and self-test questions
1. What happens if `int("hello")` is executed, and which exception can handle it?
2. What is the difference between `else` and `finally` in a `try` statement?
3. Which file mode appends content without overwriting existing content?
4. What does `with open()` do for file management?
5. Convert a Python dictionary to a JSON string. Which function do you use?
6. Parse a JSON string into a Python dictionary. Which function do you use?
7. What is the difference between `json.load()` and `json.loads()`?
8. What is the difference between `csv.reader()` and `csv.DictReader()`?
9. How do you skip the header row when using `csv.reader()`?
10. Why convert a CSV age field to `int` before comparing it with a number?

## 10. Completion checklist
- [x] Exception handling: `try`, `except`, `else`, `finally`
- [x] Common exceptions: `ValueError`, `ZeroDivisionError`, `FileNotFoundError`
- [x] Modules and import styles
- [x] File modes: `r`, `w`, `a`, `x`
- [x] File methods: `read`, `readline`, `readlines`, `write`
- [x] JSON: `dumps`, `loads`, `dump`, `load`
- [x] CSV: `reader`, `DictReader`, `writerow`, `writerows`
- [x] CSV append and filtering
- [x] Final assessment walkthrough completed

**Day 8 status: Learning and revision completed.**
