from datetime import datetime, UTC
from typing import Dict, Optional

from book_reviews_api.models.generated import Book, BookCreate, Genre

class BookService:
    def __init__(self):
        self._books: Dict[str, Book] = {}
        self._initialize_sample_data()

    def _initialize_sample_data(self):
        sample_books = [
            BookCreate(
                isbn="9780134757599",
                title="Clean Architecture",
                description="A Craftsman's Guide to Software Structure and Design",
                genre=Genre.Science
            ),
            BookCreate(
                isbn="9780132350884",
                title="Clean Code",
                description="A Handbook of Agile Software Craftsmanship",
                genre=Genre.Science
            ),
            BookCreate(
                isbn="9780316219280",
                title="Dune",
                description="Epic science fiction novel about desert planet Arrakis",
                genre=Genre.Sci_Fi
            ),
        ]
        
        for book_create in sample_books:
            book = Book(**book_create.model_dump(), created_at=datetime.now(UTC))
            self._books[book.isbn] = book

    def create_book(self, book_create: BookCreate) -> Book:
        if book_create.isbn in self._books:
            raise ValueError(f"Book with ISBN {book_create.isbn} already exists")
        
        book = Book(**book_create.model_dump(), created_at=datetime.now(UTC))
        self._books[book.isbn] = book
        return book

    def get_book_by_isbn(self, isbn: str) -> Optional[Book]:
        return self._books.get(isbn)

    def book_exists(self, isbn: str) -> bool:
        return isbn in self._books

    def list_books(self) -> list[Book]:
        return list(self._books.values())


book_service = BookService()