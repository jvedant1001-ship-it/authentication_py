
# 🔐 Database Authentication API

A RESTful User Management API built using **Python, FastAPI, SQLAlchemy, and SQLite**, implementing user registration, password hashing, login verification, and database-backed CRUD operations.

## 📌 Project Overview

This project is part of my backend development learning journey, focused on understanding authentication fundamentals and database integration using FastAPI.

The application provides REST API endpoints to register users, verify login credentials, retrieve user information, update account details, and delete user records.

Unlike a basic authentication implementation that stores data temporarily or uses JSON files, this project integrates **SQLite with SQLAlchemy ORM** to persist user information.

It also uses `pwdlib` to hash passwords before storing them in the database, avoiding the storage of plain-text passwords.

## 🎯 Objectives

-   Understand REST API development using FastAPI.
-   Learn database integration using SQLAlchemy ORM.
-   Implement user registration and login verification.
-   Understand secure password hashing and verification.
-   Perform CRUD operations on database records.
-   Learn request validation and response serialization using Pydantic.
-   Understand dependency injection and database session management in FastAPI.

## 🛠️ Technologies & Tools


| Technology | Purpose |
|---|---|
| Python | Primary programming language |
| FastAPI | Building RESTful APIs |
| SQLAlchemy | Database ORM and query operations |
| SQLite | Persistent relational database |
| Pydantic | Request validation and response schemas |
| pwdlib | Password hashing and verification |
| Uvicorn | Running the FastAPI application |
| Swagger UI | Interactive API testing |
## ✨ Features & Implementation

### 1. User Registration

-   Register new users using a username and password.
-   Validate input using Pydantic.
-   Check whether a username already exists.
-   Hash passwords before saving them.
-   Store user information in the SQLite database.

### 2. Password Hashing

Implemented password hashing using `pwdlib`.

python

```
from pwdlib import PasswordHash

password_hash = PasswordHash.recommended()

def hash_password(password: str) -> str:
    return password_hash.hash(password)

def verify_password(password: str, hashed_password: str) -> bool:
    return password_hash.verify(password, hashed_password)

```

Passwords are hashed before storage and verified during login.

### 3. User Login

-   Retrieve the user using their username.
-   Verify the provided password against the stored password hash.
-   Return an HTTP 401 error for invalid credentials.
-   Return a success message when credentials are valid.

### 4. Database Integration

-   Integrated SQLite using SQLAlchemy.
-   Created a User model using SQLAlchemy 2.0 typed mappings.
-   Used `Mapped` and `mapped_column()` for database column definitions.
-   Managed database sessions through FastAPI dependency injection.

### 5. User Management (CRUD)

Implemented the following database operations:


| Operation | HTTP Method | Endpoint | Description |
|---|---|---|---|
| Create | POST | `/sign_up` | Register a new user |
| Read | GET | `/users` | Retrieve all users |
| Read | GET | `/users/{user_id}` | Retrieve a specific user |
| Update | PATCH | `/userupdate/{user_id}` | Partially update user details |
| Delete | DELETE | `/user` | Delete a user using username and password |

### 6. Request Validation

Used Pydantic schemas to validate incoming data and structure API responses.

Three schemas are implemented:

-   `UserCreate`: Validates username and password during registration and login.
-   `UserUpdate`: Supports optional username and password updates.
-   `UserResponse`: Defines the user information returned by the API without exposing password hashes.

## ⚙️ How It Works

The application follows this workflow:

1.  A client sends an HTTP request to a FastAPI endpoint.
2.  FastAPI validates incoming data using Pydantic.
3.  The endpoint obtains a database session through dependency injection.
4.  SQLAlchemy performs the required database query or modification.
5.  Passwords are hashed using `pwdlib` before being stored.
6.  The database returns the relevant result.
7.  FastAPI serializes the response using the appropriate response schema.

### Application Architecture

text

```
              Client / Swagger UI
                      |
                      v
                 FastAPI
                      |
             Request Validation
                  Pydantic
                      |
                      v
                API Endpoints
                      |
          +-----------+-----------+
          |                       |
          v                       v
      pwdlib                  SQLAlchemy
   Password Hashing                |
          |                        v
          |                    SQLite
          |                        |
          +------------------------+
                      |
                      v
                API Response

```

## 📂 Project Structure


| File | Description |
|---|---|
| `main.py` | FastAPI application and API endpoints |
| `models.py` | SQLAlchemy database models |
| `schema.py` | Pydantic request and response schemas |
| `database.py` | Database engine and session configuration |
| `auth.py` | Password hashing and verification |
| `User.db` | SQLite database generated at runtime |
| `requirements.txt` | Project dependencies (if included) |

## 🚀 Getting Started

### Prerequisites

Make sure you have installed:

-   Python 3.10 or later
-   pip
-   Git

### 1. Clone the Repository

bash

```
git clone https://github.com/jvedant1001-ship-it/authentication_py.git

```

### 2. Navigate to the Project Directory

bash

```
cd authentication_py/project-2-db-auth

```

### 3. Create a Virtual Environment

bash

```
python -m venv venv

```

Activate it:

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
pip install fastapi uvicorn sqlalchemy pydantic pwdlib[argon2]

```

### 5. Run the Application

Assuming the FastAPI application is saved in `main.py`:

bash

```
uvicorn main:app --reload

```

### 6. Open API Documentation

Visit:

-   Swagger UI: http://127.0.0.1:8000/docs
-   ReDoc: http://127.0.0.1:8000/redoc

You can interactively test the available API endpoints using Swagger UI.

## 📊 API Testing

The following endpoints can be tested through Swagger UI:
| Method | Endpoint | Functionality |
|---|---|---|
| POST | `/sign_up` | Register a user |
| POST | `/login` | Verify login credentials |
| GET | `/users` | Retrieve all users |
| GET | `/users/{user_id}` | Retrieve a user by ID |
| PATCH | `/userupdate/{user_id}` | Update user information |
| DELETE | `/user` | Delete user using credentials |

Delete user using credentials

## 🧠 Key Learnings

Through this project, I explored:

-   Building REST APIs using FastAPI.
-   Understanding HTTP methods and status codes.
-   Working with SQLAlchemy ORM and database queries.
-   Creating and managing SQLite databases.
-   Implementing password hashing and verification.
-   Using Pydantic for request validation.
-   Managing database sessions using dependency injection.
-   Implementing CRUD operations.
-   Understanding the difference between PUT and PATCH.
-   Separating application logic into models, schemas, database configuration, and authentication modules.

## ⚠️ Current Limitations

This project focuses on learning database-backed authentication fundamentals.

Some features are not yet implemented:

-   JWT-based authentication and access tokens.
-   Protected routes requiring authenticated users.
-   Role-based access control.
-   Automated unit and integration testing.
-   Database migrations using Alembic.
-   Production-grade error handling and logging.

The current login endpoint verifies credentials but does not maintain an authenticated session or issue tokens.

The current delete endpoint accepts username and password directly rather than using an authenticated user identity. This is a learning implementation, not a production-ready authorization system.

## 🔮 Future Improvements

Planned improvements include:

-   Implement JWT authentication.
-   Add OAuth2 password bearer authentication.
-   Protect endpoints using authentication dependencies.
-   Implement user-specific authorization.
-   Add Alembic database migrations.
-   Introduce automated API testing using Pytest.
-   Improve error handling and application security.
-   Add environment-based configuration for database settings and secrets.

## 👨‍💻 About Me

**Vedant Joshi**

B.Tech Computer Science and Engineering Student

I'm a student passionate about software development, backend engineering, and exploring Artificial Intelligence and Machine Learning.

I enjoy learning through practical implementation, experimenting with new technologies, and building projects that strengthen my programming and problem-solving skills.

-   GitHub: [jvedant1001-ship-it](https://github.com/jvedant1001-ship-it)
-   LinkedIn: Vedant Joshi

## 🤝 Feedback & Collaboration

I'm continuously learning and improving through hands-on projects.

Suggestions, feedback, and contributions are always welcome. Feel free to explore the repository, share your thoughts, or connect with me.

**Learning by building. Growing through experimentation. One project at a time.**
