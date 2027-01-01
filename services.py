from inventory.errors import (
    BookNotFoundError,
    DuplicateBookError,
    InvalidPriceError,
)


def list_books(
    books: list[dict],
    genre: str | None = None,
    in_stock_only: bool = False,
    skip: int = 0,
    limit: int = 5,
) -> list[dict]:
    """Return books based on genre, stock and pagination."""

    filtered_books = [
        book
        for book in books
        if (genre is None or book["genre"].lower() == genre.lower())
        and (not in_stock_only or book["in_stock"])
    ]

    return filtered_books[skip:skip + limit]


def get_book(books: list[dict], book_id: int) -> dict:
    """Find and return a book using its ID."""

    for book in books:
        if book["id"] == book_id:
            return book

    raise BookNotFoundError(f"Book with ID {book_id} was not found.")


def search_books(books: list[dict], query: str) -> list[dict]:
    """Search books by title."""

    if len(query.strip()) < 2:
        raise ValueError("Search query must contain at least 2 characters.")
    results = [
        book
        for book in books
        if query.lower() in book["title"].lower()
    ]

    return results


def add_book(
    books: list[dict],
    *,
    title: str,
    author: str,
    genre: str,
    price: float,
    year: int | None = None,
    tags: list[str] | None = None,
) -> dict:
    """Add a new book to the inventory."""

    for book in books:
        if (
            book["title"].lower() == title.lower()
            and book["author"].lower() == author.lower()
        ):
            raise DuplicateBookError("This book already exists.")

    if price <= 0:
        raise InvalidPriceError("Price must be greater than zero.")

    new_id = max((book["id"] for book in books), default=0) + 1

    new_book = {
        "id": new_id,
        "title": title,
        "author": author,
        "genre": genre,
        "price": price,
        "year": year,
        "in_stock": True,
        "tags": tags.copy() if tags is not None else [],
        "publisher": {
            "name": "Unknown",
            "country": "Unknown"
        },
        "discount": None,
    }

    books.append(new_book)

    return new_book


def final_price(price: float, discount: float | None = None) -> float:
    """Calculate the final price after discount."""

    if price <= 0:
        raise InvalidPriceError("Price must be greater than zero.")

    if discount is not None and not 0 <= discount <= 100:
        raise InvalidPriceError("Discount must be between 0 and 100.")

    if discount is None:
        discount = 0

    return price - (price * discount / 100)


def price_stats(
    books: list[dict],
) -> tuple[float, float, float]:
    """Return minimum, maximum and average book prices."""

    if not books:
        raise ValueError("No books available to calculate statistics.")

    prices = [book["price"] for book in books]

    minimum = min(prices)
    maximum = max(prices)
    average = sum(prices) / len(prices)

    return minimum, maximum, average


def group_by_genre(books: list[dict]) -> dict[str, list[str]]:
    """Group book titles according to their genres."""

    grouped_books: dict[str, list[str]] = {}

    for book in books:
        genre = book["genre"]
        title = book["title"]

        if genre not in grouped_books:
            grouped_books[genre] = []

        grouped_books[genre].append(title)

    return grouped_books


def unique_genres(books: list[dict]) -> list[str]:
    """Return all unique genres in alphabetical order."""

    genres = {book["genre"] for book in books}

    return sorted(genres)