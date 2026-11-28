# 📘 Assignment: Building REST APIs with FastAPI

## 🎯 Objective

Build a small REST API with FastAPI and practice defining routes, handling JSON request data, and returning HTTP responses.

## 📝 Tasks

### 🛠️ Create the API Application

#### Description

Create a FastAPI application in `starter-code.py` and run it with a local development server.

#### Requirements

Completed program should:

- Create a FastAPI application instance.
- Define a `/health` endpoint that returns `{"status": "ok"}`.
- Run successfully with `python starter-code.py`.

### 🛠️ Implement a List of Books

#### Description

Add endpoints that store and retrieve books from an in-memory list.

#### Requirements

Completed program should:

- Define a Pydantic model for a book with `id`, `title`, and `author`.
- Return all books from a `GET /books` endpoint.
- Return one book by ID from a `GET /books/{book_id}` endpoint.
- Return a useful 404 response when a book ID is not found.

### 🛠️ Add and Update Books

#### Description

Extend the API so clients can create and update book records.

#### Requirements

Completed program should:

- Add a `POST /books` endpoint that validates and stores a new book.
- Add a `PUT /books/{book_id}` endpoint that updates an existing book.
- Return a 404 response when updating a book that does not exist.
- Test both endpoints using FastAPI's automatic interactive documentation.
