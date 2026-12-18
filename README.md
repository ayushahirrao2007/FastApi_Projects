# FastAPI Notes & Projects

A hands-on learning repository documenting my journey with **FastAPI**, Python backend development, and API engineering through practical examples, code experiments, and projects.

## Overview

This repository serves as a practical collection of my FastAPI learning and development work. It focuses on understanding core backend concepts and applying them through small implementations.

### Concepts Covered

- **API Routing:** Creating endpoints and handling HTTP methods (`GET`, `POST`, `PUT`, `DELETE`).
- **Path Parameters:** Extracting dynamic values from URL paths.
- **Query Parameters:** Handling optional inputs through URL queries.
- **Request & Response Handling:** Managing API requests and structuring responses.
- **Data Validation:** Using Pydantic models to validate and manage incoming data.
- **CRUD Operations:** Implementing Create, Read, Update, and Delete functionality.
- **Backend Development:** Building practical APIs and exploring real-world backend use cases.

## Getting Started

Follow these steps to run the examples locally.

### 1. Clone the Repository

```bash
git clone https://github.com/ayushahirrao2007/FastApi_Projects.git
cd FastApi_Projects
```

### 2. Install Dependencies

```bash
pip install fastapi uvicorn
```

### 3. Run the Development Server

Navigate to the project directory containing `main.py` and execute:

```bash
uvicorn main:app --reload
```

### 4. Explore the API

Once the server is running, access the following URLs:

| Resource | URL |
|---|---|
| API Base URL | http://127.0.0.1:8000 |
| Swagger UI | http://127.0.0.1:8000/docs |
| ReDoc | http://127.0.0.1:8000/redoc |

## Topics & Projects

This repository will continue to grow as I explore more FastAPI concepts and build practical backend applications.

### Implemented
- API routing and endpoint creation.
- HTTP methods and request handling.
- Path parameters.
- Basic API development with Python.

### In Progress / Upcoming
- Query parameters and advanced validation.
- Request bodies and Pydantic schemas.
- Complete CRUD API implementations.
- Exception handling and HTTP status codes.
- Database integration.
- Deploying Machine Learning models through FastAPI.

## Tech Stack

- **Language:** Python
- **Framework:** FastAPI
- **Data Validation:** Pydantic
- **ASGI Server:** Uvicorn

## Author

**Ayush Ahirrao**

- GitHub: [@ayushahirrao2007](https://github.com/ayushahirrao2007)

---

*Learning by building, experimenting, and implementing backend concepts one step at a time.*
