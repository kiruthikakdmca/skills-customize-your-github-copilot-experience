# 📘 Assignment: Building REST APIs with FastAPI

## 🎯 Objective

Build a small REST API with FastAPI to manage a collection of books. Practice defining request models, creating HTTP endpoints, and handling missing resources.

## 📝 Tasks

### 🛠️ Define the API and Book Model

#### Description
Set up the FastAPI application and define the data model used to represent books.

#### Requirements
Completed program should:

- Create a FastAPI application in `main.py`
- Define a book input model with `title` and `author` fields
- Define a book model that includes an integer `id`
- Store books in an in-memory dictionary, starting with at least one example book

### 🛠️ Implement Book Endpoints

#### Description
Add endpoints that let clients list, retrieve, create, update, and delete books.

#### Requirements
Completed program should:

- Return all books from `GET /books`
- Return one book from `GET /books/{book_id}`
- Create a book with `POST /books` and assign it a unique ID
- Update a book with `PUT /books/{book_id}`
- Delete a book with `DELETE /books/{book_id}`
- Return an HTTP 404 response when a requested book does not exist

### 🛠️ Run and Test the API

#### Description
Run the API locally and use FastAPI's interactive documentation to test each endpoint.

#### Requirements
Completed program should:

- Install the packages listed in `requirements.txt`
- Start the server with `uvicorn main:app --reload`
- Open `http://127.0.0.1:8000/docs` and try each endpoint
- Confirm that created, updated, and deleted books are reflected in later requests
