from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from book_reviews_api.api import books, reviews

app = FastAPI(
    title="Book Reviews API",
    description="A FastAPI application for managing books and reviews with spec-first development",
    version="0.1.0",
    openapi_url="/openapi.json",
    docs_url="/docs",
    redoc_url="/redoc",
)
app.openapi_version = "3.0.2"


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(books.router, tags=["books"])
app.include_router(reviews.router, tags=["reviews"])


@app.get("/")
async def root():
    return {
        "message": "Book Reviews API",
        "docs": "/docs",
        "redoc": "/redoc",
        "openapi": "/openapi.json"
    }


@app.get("/health")
async def health_check():
    return {"status": "healthy"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)