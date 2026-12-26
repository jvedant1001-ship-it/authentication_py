
# 🔐 JSON-Based Authentication API

A beginner-friendly REST API built using **Python and FastAPI** to implement basic user authentication and CRUD operations with JSON file storage.

!Python !FastAPI !JSON !Status !License

## 📌 Project Overview

This project is a simple **User Authentication REST API** developed using FastAPI.

The main objective is to understand how backend APIs handle user registration, login, and user account management.

Instead of using a traditional database, this project uses a JSON file to store user information. Python's built-in `json` module handles reading and writing user records.

The API supports basic authentication operations along with CRUD (Create, Read, Update, Delete) functionality for managing users.

This project is part of my journey toward learning backend development through practical implementation.

## 🎯 Objectives

-   Understand the fundamentals of REST API development.
-   Learn how to create API endpoints using FastAPI.
-   Implement basic user registration and login functionality.
-   Understand request validation using Pydantic models.
-   Perform CRUD operations on user records.
-   Learn file-based data persistence using JSON.
-   Handle API errors using HTTP status codes and exceptions.
-   Understand how different HTTP methods are used in backend applications.

## 🛠️ Technologies & Tools


## 🛠️ Technologies & Tools

| Technology | Purpose |
|:---|:---|
| Python | Core programming language |
| FastAPI | Building REST API endpoints |
| Pydantic | Validating incoming request data |
| JSON | Storing user information |
| Python `json` Module | Reading and writing JSON data |
| HTTPException | Handling API errors and exceptions |
| Uvicorn | Running the FastAPI application |

## ✨ Features & Implementation

### 1. User Registration

-   Allows users to create a new account.
-   Accepts a username and password.
-   Checks whether the username already exists.
-   Assigns a unique ID to each registered user.
-   Stores the new user record in a JSON file.

**Endpoint:** `POST /signup`

### 2. User Login

-   Accepts username and password.
-   Checks the provided credentials against stored user records.
-   Returns a successful response when credentials match.
-   Returns HTTP 401 when authentication fails.

**Endpoint:** `POST /login`

### 3. Retrieve All Users

-   Retrieves all registered users.
-   Returns their IDs and usernames.
-   Does not include passwords in the response.

**Endpoint:** `GET /users`

### 4. Retrieve User by ID

-   Searches for a user using their unique ID.
-   Returns the corresponding user information.

**Endpoint:** `GET /users/{user_id}`

### 5. Update User Information

-   Allows users to update their username or password.
-   Supports updating either field independently.
-   Checks for duplicate usernames before updating.
-   Saves the updated information to JSON storage.

**Endpoint:** `PUT /users/{user_id}`

### 6. Delete User Account

-   Identifies the user using their ID.
-   Verifies the submitted username and password.
-   Removes the user record if the credentials match.
-   Saves the updated user data.

**Endpoint:** `DELETE /users/{user_id}`

## ⚙️ How It Works

The application follows a simple file-based architecture.

1.  **API Request:** A client sends an HTTP request to one of the available endpoints.
2.  **Data Validation:** FastAPI uses Pydantic models to validate the incoming request data.
3.  **Data Retrieval:** The storage functions load existing user records from `user.json`.
4.  **Business Logic:** The application performs registration, authentication, retrieval, updating, or deletion.
5.  **Data Persistence:** Modified user records are saved back into the JSON file.
6.  **API Response:** FastAPI returns the appropriate response or HTTP error.

### User ID Generation

The application generates user IDs by finding the highest existing ID and adding one.

For example:

-   First user: ID `1`
-   Second user: ID `2`
-   Third user: ID `3`

This logic is implemented through the `get_next_id()` function.

### JSON Storage

User records are maintained in a JSON structure.

Example structure (illustrative):

json

```
{
    "users": [
        {
            "id": 1,
            "username": "example_user",
            "password": "example_password"
        }
    ]
}

```

The actual application stores passwords as plain text. This example is for understanding the storage structure, not a recommendation for real authentication systems.

## 🔗 API Endpoints


## 🔗 API Endpoints

| HTTP Method | Endpoint | Description |
|:---|:---|:---|
| `GET` | `/` | Returns a welcome message |
| `POST` | `/signup` | Registers a new user |
| `POST` | `/login` | Authenticates a user |
| `GET` | `/users` | Retrieves all registered users |
| `GET` | `/users/{user_id}` | Retrieves a user by ID |
| `PUT` | `/users/{user_id}` | Updates user information |
| `DELETE` | `/users/{user_id}` | Deletes a user account |

### Example Request

**User Registration**

json

```
{
    "username": "vedant",
    "password": "example123"
}

```

**Successful Response**

json

```
{
    "message": "Signup successful",
    "id": 1
}

```

_The response illustrates the response format; the ID depends on the existing stored records._

## 🚀 Getting Started

### Prerequisites

Make sure you have the following installed:

-   Python 3.10 or later
-   pip (Python package manager)
-   Git

### 1. Clone the Repository

bash

```
git clone https://github.com/jvedant1001-ship-it/authentication_py.git

```

### 2. Navigate to the Project Directory

bash

```
cd authentication_py/project-1-json-auth-api

```

### 3. Create a Virtual Environment

bash

```
python -m venv venv

```

Activate the environment:

**Windows:**

bash

```
venv\Scripts\activate

```

**Linux / macOS:**

bash

```
source venv/bin/activate

```

### 4. Install Dependencies

bash

```
pip install fastapi uvicorn

```

### 5. Run the Application

The exact Uvicorn command depends on the Python filename containing the FastAPI application.

See the execution instructions after confirming the entry-point filename.

### 6. Explore API Documentation

Once the server is running, FastAPI provides interactive API documentation.

-   Swagger UI: `http://127.0.0.1:8000/docs`
-   ReDoc: `http://127.0.0.1:8000/redoc`

You can use these interfaces to explore endpoints and send API requests.

## 📁 Project Structure

text

```
authentication_py/
│
├── project-0-basic-fastapi-auth/
│
├── project-1-json-auth-api/
│   ├── [FastAPI application file]
│   ├── storage.py
│   └── user.json (created when applicable)
│
└── .gitignore

```

_The application filename and exact JSON file presence should be confirmed against the repository before finalizing this tree._

## 📚 Key Learnings

Through this project, I explored:

-   Building REST APIs using FastAPI.
-   Understanding HTTP methods such as GET, POST, PUT, and DELETE.
-   Creating request models using Pydantic.
-   Implementing basic authentication logic.
-   Performing CRUD operations.
-   Reading and writing JSON files using Python.
-   Generating unique user IDs.
-   Handling errors using HTTP status codes.
-   Separating storage operations into reusable functions.
-   Understanding the fundamentals of backend application development.

## ⚠️ Limitations

This project is developed for learning purposes and is not intended for production use.

Some current limitations include:

-   Passwords are stored in plain text rather than securely hashed.
-   JSON file storage does not provide the reliability and concurrency support of a database.
-   Login does not generate JWT tokens or maintain authenticated sessions.
-   There is no token-based authorization for protected endpoints.
-   Additional input validation and security measures are needed.
-   The individual user retrieval endpoint needs explicit handling for nonexistent IDs.
-   There is no automated test suite included in the provided implementation.

## 🔮 Future Improvements

The following are potential improvements, not currently implemented features:

-   Implement secure password hashing using bcrypt or Argon2.
-   Integrate SQLite or PostgreSQL for persistent database storage.
-   Add JWT-based authentication.
-   Implement protected routes and authorization.
-   Add email validation and stronger password requirements.
-   Introduce automated API testing using Pytest.
-   Improve error handling and response consistency.
-   Add environment-based configuration.
-   Implement logging for easier debugging.

## 👨‍💻 About Me

**Vedant Joshi**

B.Tech Computer Science and Engineering Student

I am a computer science student exploring software development, backend engineering, and AI/ML through practical projects.

I believe in learning by building projects, experimenting with different technologies, and continuously improving my programming skills.

-   GitHub: [jvedant1001-ship-it](https://github.com/jvedant1001-ship-it)
-   LinkedIn: [Vedant Joshi](https://www.linkedin.com/in/vedant-joshi-4926793b9/)

## 🤝 Feedback & Collaboration

I am continuously learning and improving my development skills.

Suggestions, feedback, and constructive criticism are always welcome. Feel free to explore the project, share your ideas, or collaborate on future improvements.

**Learning by building. Growing through experimentation. One project at a time.**