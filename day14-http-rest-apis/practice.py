"""
Day 14 – HTTP & REST APIs
Practice file

Before running the HTTP example:
    python -m pip install requests
"""

import json


def practice_json_conversion():
    """Practice Python dictionary <-> JSON string conversion."""
    student = {
        "id": 1,
        "name": "Pavan",
        "course": "GenAI",
        "is_student": True,
    }

    # Python dictionary -> JSON string
    json_text = json.dumps(student, indent=4)
    print("JSON string:")
    print(json_text)

    # JSON string -> Python dictionary
    restored_student = json.loads(json_text)
    print("\nRestored Python dictionary:")
    print(restored_student)
    print("Data type:", type(restored_student).__name__)


def practice_json_file():
    """Practice writing JSON to a file and reading it back."""
    student = {"id": 2, "name": "Sneha", "course": "Python"}

    with open("day14_student.json", "w", encoding="utf-8") as file:
        json.dump(student, file, indent=4)

    with open("day14_student.json", "r", encoding="utf-8") as file:
        loaded_student = json.load(file)

    print("\nData read from JSON file:")
    print(loaded_student)


def practice_get_request():
    """Send a GET request to a public practice API."""
    try:
        import requests

        url = "https://jsonplaceholder.typicode.com/users"
        response = requests.get(url, timeout=15)

        print("\nHTTP status code:", response.status_code)

        if response.status_code == 200:
            users = response.json()
            print("First user's name:", users[0]["name"])
        else:
            print("Request failed:", response.status_code)

    except ImportError:
        print("\nThe requests package is not installed.")
        print("Install it using: python -m pip install requests")
    except Exception as error:
        print("\nRequest error:", error)


if __name__ == "__main__":
    practice_json_conversion()
    practice_json_file()
    practice_get_request()
