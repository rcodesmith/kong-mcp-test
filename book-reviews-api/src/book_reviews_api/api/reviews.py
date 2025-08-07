from fastapi import APIRouter, HTTPException, status
from typing import List

from book_reviews_api.models.generated import BookReview, BookReviewCreate, Error
from book_reviews_api.services.review_service import review_service
from book_reviews_api.services.book_service import book_service

router = APIRouter()


@router.post(
    "/reviews",
    response_model=BookReview,
    status_code=status.HTTP_201_CREATED,
    responses={
        400: {"model": Error, "description": "Invalid input data"},
        404: {"model": Error, "description": "Book not found"},
    },
    summary="Add a book review",
    description="Add a new review for a book"
)
async def add_book_review(review_create: BookReviewCreate) -> BookReview:
    if not book_service.book_exists(review_create.isbn):
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Book with ISBN {review_create.isbn} not found"
        )
    
    review = review_service.create_review(review_create)
    return review


@router.get(
    "/books/{isbn}/reviews",
    response_model=List[BookReview],
    responses={
        404: {"model": Error, "description": "Book not found"},
    },
    summary="Get book reviews",
    description="Retrieve all reviews for a specific book by ISBN"
)
async def get_book_reviews(isbn: str) -> List[BookReview]:
    if not book_service.book_exists(isbn):
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Book with ISBN {isbn} not found"
        )
    
    reviews = review_service.get_reviews_by_isbn(isbn)
    return reviews


@router.get(
    "/reviews",
    response_model=List[BookReview],
    summary="List all reviews",
    description="Retrieve all reviews in the system (for testing purposes)"
)
async def list_all_reviews() -> List[BookReview]:
    return review_service.list_all_reviews()