import pytest
from fastapi.testclient import TestClient
from book_reviews_api.main import app
from book_reviews_api.services.book_service import book_service
from book_reviews_api.services.review_service import review_service

client = TestClient(app)


@pytest.fixture(autouse=True)
def reset_services():
    book_service._books.clear()
    book_service._initialize_sample_data()
    review_service._reviews.clear()
    review_service._initialize_sample_data()


def test_add_book_review():
    review_data = {
        "isbn": "9780134757599",  # Existing book
        "title": "Great book for developers",
        "review_text": "This book changed how I think about software architecture.",
        "rating": 5
    }
    
    response = client.post("/reviews", json=review_data)
    assert response.status_code == 201
    
    response_data = response.json()
    assert response_data["isbn"] == review_data["isbn"]
    assert response_data["title"] == review_data["title"]
    assert response_data["review_text"] == review_data["review_text"]
    assert response_data["rating"] == review_data["rating"]
    assert "id" in response_data
    assert "created_at" in response_data


def test_add_review_for_nonexistent_book():
    review_data = {
        "isbn": "9999999999999",  # Non-existent book
        "title": "Review for non-existent book",
        "review_text": "This should fail",
        "rating": 3
    }
    
    response = client.post("/reviews", json=review_data)
    assert response.status_code == 404
    assert "not found" in response.json()["detail"]


def test_add_review_invalid_data():
    # Missing required fields
    review_data = {
        "isbn": "9780134757599",
        "title": "Incomplete review",
        # missing review_text and rating
    }
    
    response = client.post("/reviews", json=review_data)
    assert response.status_code == 422


def test_add_review_invalid_rating():
    # Rating out of range
    review_data = {
        "isbn": "9780134757599",
        "title": "Invalid rating",
        "review_text": "This has an invalid rating",
        "rating": 6  # Should be 1-5
    }
    
    response = client.post("/reviews", json=review_data)
    assert response.status_code == 422


def test_get_book_reviews():
    # Get reviews for existing book
    response = client.get("/books/9780134757599/reviews")
    assert response.status_code == 200
    
    reviews = response.json()
    assert isinstance(reviews, list)
    assert len(reviews) >= 2  # Should have sample reviews
    
    # Check that all reviews are for the correct book
    for review in reviews:
        assert review["isbn"] == "9780134757599"
        assert "id" in review
        assert "title" in review
        assert "review_text" in review
        assert "rating" in review
        assert "created_at" in review
        assert 1 <= review["rating"] <= 5


def test_get_reviews_for_nonexistent_book():
    response = client.get("/books/9999999999999/reviews")
    assert response.status_code == 404
    assert "not found" in response.json()["detail"]


def test_get_reviews_for_book_with_no_reviews():
    # First create a new book
    book_data = {
        "isbn": "9780451524935",
        "title": "1984",
        "description": "Dystopian novel",
        "genre": "Sci-Fi"
    }
    client.post("/books", json=book_data)
    
    # Then get reviews for it (should be empty)
    response = client.get("/books/9780451524935/reviews")
    assert response.status_code == 200
    
    reviews = response.json()
    assert isinstance(reviews, list)
    assert len(reviews) == 0


def test_list_all_reviews():
    response = client.get("/reviews")
    assert response.status_code == 200
    
    reviews = response.json()
    assert isinstance(reviews, list)
    assert len(reviews) >= 3  # At least the sample data
    
    # Check that all required fields are present
    for review in reviews:
        assert "id" in review
        assert "isbn" in review
        assert "title" in review
        assert "review_text" in review
        assert "rating" in review
        assert "created_at" in review
        assert 1 <= review["rating"] <= 5


def test_review_text_length_validation():
    # Test with review text too long
    review_data = {
        "isbn": "9780134757599",
        "title": "Long review",
        "review_text": "x" * 2001,  # Exceeds max length of 2000
        "rating": 4
    }
    
    response = client.post("/reviews", json=review_data)
    assert response.status_code == 422


def test_review_title_length_validation():
    # Test with title too long
    review_data = {
        "isbn": "9780134757599",
        "title": "x" * 101,  # Exceeds max length of 100
        "review_text": "Good book",
        "rating": 4
    }
    
    response = client.post("/reviews", json=review_data)
    assert response.status_code == 422


def test_workflow_create_book_then_add_review():
    # Test complete workflow: create book, then add review
    
    # Step 1: Create a new book
    book_data = {
        "isbn": "9780007117116",
        "title": "The Hobbit",
        "description": "Fantasy adventure novel",
        "genre": "Fantasy"
    }
    
    book_response = client.post("/books", json=book_data)
    assert book_response.status_code == 201
    
    # Step 2: Add a review for the book
    review_data = {
        "isbn": "9780007117116",
        "title": "Classic fantasy tale",
        "review_text": "Tolkien's masterpiece that started it all.",
        "rating": 5
    }
    
    review_response = client.post("/reviews", json=review_data)
    assert review_response.status_code == 201
    
    # Step 3: Get reviews for the book
    reviews_response = client.get("/books/9780007117116/reviews")
    assert reviews_response.status_code == 200
    
    reviews = reviews_response.json()
    assert len(reviews) == 1
    assert reviews[0]["title"] == "Classic fantasy tale"