
from tabulate import tabulate

from inventory.services import (
    list_books,
    get_book,
    search_books,
    add_book,
    price_stats,
    group_by_genre,
    unique_genres,
)

from inventory.storage import save_books, load_books

from inventory.errors import (
    BookNotFoundError,
    DuplicateBookError,
    InvalidPriceError,
    InventoryError,
)


def show_menu() -> None:
    """Display the main menu."""

    print("\n===== BOOKS INVENTORY MANAGER =====")
    print("1. List books")
    print("2. Get book by ID")
    print("3. Search by title")
    print("4. Add a book")
    print("5. Price stats")
    print("6. Group by genre")
    print("7. Save to file")
    print("8. Exit")


def display_books(books: list[dict]) -> None:
    """Display books in table format."""

    if not books:
        print("No books found.")
        return

    table_data = []

    for book in books:
        table_data.append([
            book["id"],
            book["title"],
            book["author"],
            book["genre"],
            book["price"],
            book["in_stock"],
        ])

    print(tabulate(
        table_data,
        headers=["ID", "Title", "Author", "Genre", "Price", "In Stock"],
        tablefmt="grid"
    ))


def handle_list_books(books: list[dict]) -> None:
    """Handle the list books option."""

    genre = input("Enter genre or press Enter for all: ").strip()

    in_stock = input(
        "Show only books in stock? (yes/no): "
    ).strip().lower()

    books_to_display = list_books(
        books,
        genre=genre if genre else None,
        in_stock_only=in_stock == "yes",
    )

    display_books(books_to_display)


def handle_get_book(books: list[dict]) -> None:
    """Handle the get book by ID option."""

    book_id = int(input("Enter book ID: "))

    book = get_book(books, book_id)

    display_books([book])


def handle_search_books(books: list[dict]) -> None:
    """Handle the search books option."""

    query = input("Enter book title to search: ").strip()

    results = search_books(books, query)
    print("Search completed successfully")
    display_books(results)


def handle_add_book(books: list[dict]) -> None:
    """Handle the add book option."""

    title = input("Enter book title: ").strip()
    author = input("Enter author name: ").strip()
    genre = input("Enter genre: ").strip()

    price = float(input("Enter book price: "))

    year_input = input(
        "Enter publication year (or press Enter to skip): "
    ).strip()

    year = int(year_input) if year_input else None

    new_book = add_book(
        books,
        title=title,
        author=author,
        genre=genre,
        price=price,
        year=year,
    )

    print("\nBook added successfully!")
    display_books([new_book])


def handle_price_stats(books: list[dict]) -> None:
    """Handle the price statistics option."""

    minimum, maximum, average = price_stats(books)

    table_data = [
        ["Minimum Price", minimum],
        ["Maximum Price", maximum],
        ["Average Price", round(average, 2)],
    ]

    print(tabulate(
        table_data,
        headers=["Statistic", "Amount (₹)"],
        tablefmt="grid"
    ))


def handle_group_books(books: list[dict]) -> None:
    """Handle the group books option."""

    grouped_books = group_by_genre(books)

    if not grouped_books:
        print("No books available to group.")
        return

    for genre, titles in grouped_books.items():
        print(f"\n{genre.upper()}")

        for title in titles:
            print(f" - {title}")

    print("\nAvailable genres:", ", ".join(unique_genres(books)))


def handle_save_books(books: list[dict]) -> None:
    """Handle the save books option."""

    save_books(books)


def main() -> None:
    """Run the Books Inventory Manager."""

    books = load_books()

    while True:
        show_menu()

        try:
            choice_input = input("\nChoose an option (1-8): ")

            # Validate menu input before converting it to an integer.
            if not choice_input.isdigit():
                print("Please enter a valid number.")
                continue

            choice = int(choice_input)

            if choice == 1:
                handle_list_books(books)

            elif choice == 2:
                handle_get_book(books)

            elif choice == 3:
                handle_search_books(books)

            elif choice == 4:
                handle_add_book(books)

            elif choice == 5:
                handle_price_stats(books)

            elif choice == 6:
                handle_group_books(books)

            elif choice == 7:
                handle_save_books(books)

            elif choice == 8:
                print("Exiting Books Inventory Manager...")
                break

            else:
                print("Please choose a number between 1 and 8.")

        except ValueError as error:
            print(error)

        except BookNotFoundError as error:
            print(error)

        except DuplicateBookError as error:
            print(error)

        except InvalidPriceError as error:
            print(error)

        except InventoryError as error:
            print(error)

        except Exception as error:
            print(f"Unexpected error: {error}")

        finally:
            print("Menu operation finished.")


if __name__ == "__main__":
    try:
        main()
    finally:
        print("Session ended.")