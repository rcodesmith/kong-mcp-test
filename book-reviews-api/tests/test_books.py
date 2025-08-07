import pytest
from fastapi.testclient import TestClient
from book_reviews_api.main import app
from book_reviews_api.services.book_service import book_service

client = TestClient(app)


@pytest.fixture(autouse=True)
def reset_book_service():
    book_service._books.clear()
    book_service._initialize_sample_data()


def test_register_book():
    book_data = {
        "isbn": "9780451524935",
        "title": "1984",
        "description": "Dystopian social science fiction novel",
        "genre": "Sci-Fi"
    }
    
    response = client.post("/books", json=book_data)
    assert response.status_code == 201
    
    response_data = response.json()
    assert response_data["isbn"] == book_data["isbn"]
    assert response_data["title"] == book_data["title"]
    assert response_data["description"] == book_data["description"]
    assert response_data["genre"] == book_data["genre"]
    assert "created_at" in response_data


def test_register_book_duplicate_isbn():
    book_data = {
        "isbn": "9780134757599",  # This ISBN already exists in sample data
        "title": "Duplicate Book",
        "description": "This should fail",
        "genre": "Drama"
    }
    
    response = client.post("/books", json=book_data)
    assert response.status_code == 409
    assert "already exists" in response.json()["detail"]


def test_register_book_invalid_data():
    # Missing required field
    book_data = {
        "isbn": "9780451524935",
        "title": "1984",
        # missing description and genre
    }
    
    response = client.post("/books", json=book_data)
    assert response.status_code == 422


def test_get_book_by_isbn():
    # Test getting existing book
    response = client.get("/books/9780134757599")
    assert response.status_code == 200
    
    response_data = response.json()
    assert response_data["isbn"] == "9780134757599"
    assert response_data["title"] == "Clean Architecture"


def test_get_book_by_isbn_not_found():
    response = client.get("/books/9999999999999")
    assert response.status_code == 404
    assert "not found" in response.json()["detail"]


def test_list_books():
    response = client.get("/books")
    assert response.status_code == 200
    
    books = response.json()
    assert isinstance(books, list)
    assert len(books) >= 3  # At least the sample data
    
    # Check that all required fields are present
    for book in books:
        assert "isbn" in book
        assert "title" in book
        assert "description" in book
        assert "genre" in book
        assert "created_at" in book


def test_book_isbn_validation():
    # Test with invalid ISBN format
    book_data = {
        "isbn": "invalid-isbn",
        "title": "Test Book", 
        "description": "Test description",
        "genre": "Mystery"
    }
    
    response = client.post("/books", json=book_data)
    assert response.status_code == 422


def test_book_genre_validation():
    # Test with invalid genre
    book_data = {
        "isbn": "9780451524935",
        "title": "Test Book",
        "description": "Test description",
        "genre": "InvalidGenre"
    }
    
    response = client.post("/books", json=book_data)
    assert response.status_code == 422


def test_book_title_length_validation():
    # Test with title too long
    book_data = {
        "isbn": "9780451524935",
        "title": "x" * 201,  # Exceeds max length of 200
        "description": "Test description",
        "genre": "Mystery"
    }
    
    response = client.post("/books", json=book_data)
    assert response.status_code == 422