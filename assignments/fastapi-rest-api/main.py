from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Book API")


class BookInput(BaseModel):
    title: str
    author: str


class Book(BookInput):
    id: int


books: dict[int, Book] = {
    1: Book(id=1, title="The Hobbit", author="J. R. R. Tolkien"),
}
next_book_id = 2


@app.get("/books", response_model=list[Book])
def list_books() -> list[Book]:
    # TODO: Return all books.
    raise NotImplementedError


@app.get("/books/{book_id}", response_model=Book)
def get_book(book_id: int) -> Book:
    # TODO: Return the requested book or raise HTTPException with status code 404.
    raise NotImplementedError


@app.post("/books", response_model=Book, status_code=201)
def create_book(book_input: BookInput) -> Book:
    # TODO: Create a book, assign it next_book_id, and store it.
    raise NotImplementedError


@app.put("/books/{book_id}", response_model=Book)
def update_book(book_id: int, book_input: BookInput) -> Book:
    # TODO: Replace the book's title and author, or raise HTTPException with status code 404.
    raise NotImplementedError


@app.delete("/books/{book_id}")
def delete_book(book_id: int) -> dict[str, str]:
    # TODO: Delete the book or raise HTTPException with status code 404.
    raise NotImplementedError
