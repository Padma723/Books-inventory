import json

from inventory.data import BOOKS
from inventory.errors import InventoryError


def save_books(
    books: list[dict],
    path: str = "books.json"
) -> None:
    """Save books into a JSON file."""

    try:
        with open(path, "w", encoding="utf-8") as file:
            json.dump(books, file, indent=4)

    except OSError as error:
        raise InventoryError("Unable to save books.") from error

    else:
        print("Books saved successfully.")

    finally:
        print("Storage operation finished.")


def load_books(path: str = "books.json") -> list[dict]:
    """Load books from a JSON file."""

    try:
        with open(path, "r", encoding="utf-8") as file:
            books = json.load(file)

    except FileNotFoundError:
        print("File not found. Loading starter books.")
        return [book.copy() for book in BOOKS]

    except json.JSONDecodeError as error:
        raise InventoryError("books.json is corrupted.") from error

    except OSError as error:
        raise InventoryError("Unable to load books.") from error

    else:
        if not books:
            print("No saved books found. Loading starter books.")
            return [book.copy() for book in BOOKS]

        print("Books loaded successfully.")
        return books

    finally:
        print("Storage operation finished.")