# Day 14 – HTTP & REST APIs

## Learning objectives
Understand how clients and servers communicate over HTTP, how REST APIs organize resources, and how Python applications exchange JSON data through APIs.

## 1. HTTP
HTTP (HyperText Transfer Protocol) is an application-layer protocol used for communication between clients and servers.

Typical flow:
1. A client sends an HTTP request.
2. The server processes the request.
3. The server returns an HTTP response.
4. The client uses the response.

### HTTP vs HTTPS
- **HTTP:** Does not encrypt communication by itself.
- **HTTPS:** Uses TLS to encrypt communication between client and server.

## 2. Client and server
- **Client:** An application or device that initiates a request, such as a browser, mobile app, Postman, or Python program.
- **Server:** A program or computer that receives requests, performs processing, and returns responses.

In a GenAI application, a frontend can send a user's prompt to a FastAPI backend. The backend can call an LLM service and return the generated answer.

## 3. HTTP request and response

An HTTP request commonly contains:
- **Method:** The action requested.
- **URL/path:** The resource being accessed.
- **Headers:** Metadata about the request.
- **Body:** Optional data sent with the request.

Example request:

```http
POST /chat HTTP/1.1
Host: example.com
Content-Type: application/json

{
  "question": "What is Python?"
}
```

An HTTP response commonly contains:
- **Status line:** HTTP version and status code.
- **Headers:** Metadata about the response.
- **Body:** The returned content, when present.

Example response:

```http
HTTP/1.1 200 OK
Content-Type: application/json

{
  "answer": "Python is a programming language."
}
```

## 4. HTTP methods

| Method | Typical purpose | Example |
|---|---|---|
| GET | Retrieve a resource | `GET /students` |
| POST | Create a resource or submit data for processing | `POST /students` |
| PUT | Replace a resource representation | `PUT /students/1` |
| PATCH | Partially update a resource | `PATCH /students/1` |
| DELETE | Delete a resource | `DELETE /students/1` |

Notes:
- GET is intended for retrieving data.
- POST is commonly used to create resources or submit data.
- PUT generally replaces the target resource representation.
- PATCH applies a partial modification.
- DELETE requests removal of a resource.

## 5. HTTP status codes

| Code | Meaning | Example |
|---|---|---|
| 200 | OK | Request succeeded |
| 201 | Created | Resource created |
| 400 | Bad Request | Invalid request data |
| 401 | Unauthorized | Missing or invalid authentication |
| 404 | Not Found | Resource does not exist |
| 500 | Internal Server Error | Unexpected server-side failure |

Status-code categories:
- `1xx`: Informational
- `2xx`: Success
- `3xx`: Redirection
- `4xx`: Client errors
- `5xx`: Server errors

## 6. JSON

JSON means **JavaScript Object Notation**. It is a text-based data format commonly used to exchange data between applications.

Example:

```json
{
  "id": 1,
  "name": "Pavan",
  "age": 23,
  "is_student": true,
  "skills": ["Python", "SQL", "GenAI"],
  "address": null
}
```

JSON value types:
- String: `"Pavan"`
- Number: `23`
- Boolean: `true` or `false`
- Null: `null`
- Array: `["Python", "SQL"]`
- Object: `{"name": "Pavan"}`

### JSON and Python dictionaries
A Python dictionary is a Python data structure. JSON is a language-independent text format.
- Python uses `True`, `False`, and `None`.
- JSON uses `true`, `false`, and `null`.
- JSON strings and object keys use double quotes.

### Python's built-in `json` module

```python
import json

student = {"name": "Pavan", "age": 23}

# Python object -> JSON string
json_text = json.dumps(student)

# JSON string -> Python object
python_data = json.loads(json_text)

# Write Python object to a JSON file
with open("student.json", "w", encoding="utf-8") as file:
    json.dump(student, file, indent=4)

# Read JSON data from a file
with open("student.json", "r", encoding="utf-8") as file:
    loaded_student = json.load(file)
```

| Function | Purpose |
|---|---|
| `json.dumps()` | Python object to JSON string |
| `json.loads()` | JSON string to Python object |
| `json.dump()` | Write JSON to a file |
| `json.load()` | Read JSON from a file |

## 7. REST API fundamentals

REST means **Representational State Transfer**. It is an architectural style for designing networked APIs. REST APIs commonly use HTTP and JSON.

Example student-resource endpoints:

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/students` | Retrieve all students |
| GET | `/students/1` | Retrieve student 1 |
| POST | `/students` | Create a student |
| PUT | `/students/1` | Replace student 1 |
| PATCH | `/students/1` | Partially update student 1 |
| DELETE | `/students/1` | Delete student 1 |

An **endpoint** is an API URL/path through which a resource or operation can be accessed.

Important REST constraints and ideas:
- **Client-server:** Separates client responsibilities from server responsibilities.
- **Stateless:** Each request contains the information needed to process it; the server does not rely on stored client session state between requests.
- **Cacheable:** Responses should indicate whether they can be cached.
- **Uniform interface:** Resources are accessed through a consistent interface.
- **Layered system:** A client does not need to know whether it is communicating with the final server or an intermediary.

REST is an architectural style; not every HTTP API necessarily follows REST.

## 8. How this connects to GenAI applications

A common request flow:
1. A user enters a prompt in a frontend.
2. The frontend sends a JSON HTTP request to a FastAPI backend.
3. The backend validates the input.
4. The backend calls an LLM API.
5. The backend returns a JSON response.
6. The frontend displays the answer.

Example request body:

```json
{
  "question": "Explain machine learning in simple terms."
}
```

Example response body:

```json
{
  "answer": "Machine learning is a way for computers to learn patterns from data."
}
```

## 9. Python HTTP request example

Install the `requests` package if it is not already installed:

```bash
python -m pip install requests
```

Example:

```python
import requests

url = "https://jsonplaceholder.typicode.com/users"

response = requests.get(url, timeout=15)

print("Status:", response.status_code)

if response.status_code == 200:
    users = response.json()
    print(users)
else:
    print("Request failed:", response.status_code)
```

Use a timeout for network requests. Check the status code and handle possible request exceptions in production code.

## 10. Interview revision questions

1. What is HTTP?
2. What is the difference between HTTP and HTTPS?
3. What are a client and a server?
4. What is an HTTP request?
5. What is an HTTP response?
6. What information can HTTP headers contain?
7. Explain GET, POST, PUT, PATCH, and DELETE.
8. What is the difference between PUT and PATCH?
9. What do status codes 200, 201, 400, 401, 404, and 500 mean?
10. What are the HTTP status-code categories?
11. What is JSON?
12. How is JSON different from a Python dictionary?
13. Explain `dump`, `dumps`, `load`, and `loads`.
14. What is REST?
15. What is an API endpoint?
16. What does statelessness mean?
17. How can a FastAPI backend communicate with an LLM API?
18. Why is JSON commonly used in APIs?

## 11. Day 14 completion record

- [x] HTTP and HTTPS fundamentals
- [x] Client-server architecture
- [x] HTTP request and response
- [x] HTTP methods
- [x] HTTP status codes
- [x] JSON and Python JSON module
- [x] REST API fundamentals
- [x] Final assessment: 8/8

**Status: Day 14 completed.**

**Next roadmap day: Day 15 – FastAPI.**
