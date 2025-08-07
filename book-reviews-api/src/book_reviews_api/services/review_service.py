import uuid
from datetime import datetime, UTC
from typing import Dict, List

from book_reviews_api.models.generated import BookReview, BookReviewCreate

class ReviewService:
    def __init__(self):
        self._reviews: Dict[str, BookReview] = {}
        self._initialize_sample_data()

    def _initialize_sample_data(self):
        sample_reviews = [
            BookReviewCreate(
                isbn="9780134757599",
                title="Excellent guide for software architects",
                review_text="This book provides comprehensive insights into clean architecture principles and how to structure software systems for maintainability.",
                rating=5
            ),
            BookReviewCreate(
                isbn="9780134757599", 
                title="Must-read for developers",
                review_text="Robert Martin's expertise shines through in this detailed exploration of architectural patterns.",
                rating=4
            ),
            BookReviewCreate(
                isbn="9780316219280",
                title="Epic masterpiece",
                review_text="Frank Herbert created an incredible universe with complex political and ecological themes.",
                rating=5
            ),
        ]
        
        for review_create in sample_reviews:
            review_id = f"review_{uuid.uuid4().hex[:8]}"
            review = BookReview(
                **review_create.model_dump(), 
                id=review_id, 
                created_at=datetime.now(UTC)
            )
            self._reviews[review_id] = review

    def create_review(self, review_create: BookReviewCreate) -> BookReview:
        review_id = f"review_{uuid.uuid4().hex[:8]}"
        review = BookReview(
            **review_create.model_dump(),
            id=review_id,
            created_at=datetime.now(UTC)
        )
        self._reviews[review_id] = review
        return review

    def get_reviews_by_isbn(self, isbn: str) -> List[BookReview]:
        return [
            review for review in self._reviews.values()
            if review.isbn == isbn
        ]

    def get_review_by_id(self, review_id: str) -> BookReview:
        return self._reviews.get(review_id)

    def list_all_reviews(self) -> List[BookReview]:
        return list(self._reviews.values())


review_service = ReviewService()