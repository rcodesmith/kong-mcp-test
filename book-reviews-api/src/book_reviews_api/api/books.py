from fastapi import APIRouter, HTTPException, status
from typing import List

from book_reviews_api.models.generated import Book, BookCreate, Error
from book_reviews_api.services.book_service import book_service

router = APIRouter()


@router.post(
    "/books",
    response_model=Book,
    status_code=status.HTTP_201_CREATED,
    responses={
        400: {"model": Error, "description": "Invalid input data"},
        409: {"model": Error, "description": "Book with this ISBN already exists"},
    },
    summary="Register a new book",
    description="Add a new book to the system"
)
async def register_book(book_create: BookCreate) -> Book:
    try:
        book = book_service.create_book(book_create)
        return book
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=str(e)
        )


@router.get(
    "/books/{isbn}",
    response_model=Book,
    responses={
        404: {"model": Error, "description": "Book not found"},
    },
    summary="Find book by ISBN",
    description="Retrieve a book by its ISBN"
)
async def get_book_by_isbn(isbn: str) -> Book:
    book = book_service.get_book_by_isbn(isbn)
    if not book:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Book with ISBN {isbn} not found"
        )
    return book


@router.get(
    "/books",
    response_model=List[Book],
    summary="List all books",
    description="Retrieve all books in the system (for testing purposes)"
)
async def list_books() -> List[Book]:
    return book_service.list_books()