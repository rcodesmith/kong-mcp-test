# Story: Create FastAPI project with OpenAPI support

## Description

We need a Python FastAPI-based project which supports OpenAPI Spec.  Specifically, we wish to
support following an spec-first model, where we define an API interface using OpenAPI Spec,
and then generate Data Transfer Objects (DTOs) and the skeleton of the API from it.

Please create me a starter project that includes the APIs returning some mock data, DTOs,
project dependencies and management, and unit tests.

The domain of the APIs I'd like to create is book reviews.

I'd like to create the following APIs:

- Register book: Takes in a book and adds it to the system
- Find book by ISBN: Looks up a book by ISBN
- Add book review: Takes in a book review and adds it to the system
- Get book reviews: Get the book reviews associated with an ISBN

The book domain model:

- ISBN (Str) : Unique identifier
- Title (Str) : Str
- Description (Str)
- Genre (Str) : Enumeration of Mystery, Sci-Fi, Fantasy, Drama, Historical, Science

The Book review domain model:

- ISBN (Str): Identifies book that the review is for
- Title (Str): Title of the review
- Review Text (Str): The review text
- Rating (Int): Numerical rating, from 1-5


## Acceptance Criteria

- [ ] Python FastAPI project created, using uv for dependencies and project management
- [ ] Project uses FastAPI, 
- [ ] Project uses https://github.com/koxudaxi/datamodel-code-generator to generate code from the OpenAPI Spec
- [ ] APIs generated to register a book, find book by ISBN, add book review, and get book reviews.  Mock implementation of these APIs is created.
- [ ] OpenAPI Spec is generated per the description in story
- [ ] DTOs generated that correspond to the OpenAPI Spec
- [ ] Unit tests created for the APIs
- [ ] Full README.md with instructions on running the project, tests, and describing the techology and architecture.
- [ ] uv command to generate code from OpenAPI Spec
