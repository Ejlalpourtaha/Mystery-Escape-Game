
import json


# Save books in JSON file
def save_books(books):
    with open("books.json", "w", encoding="utf-8") as file:
        json.dump(books, file, ensure_ascii=False, indent=4)


# Load saved books
def load_books():
    try:
        with open("books.json", "r", encoding="utf-8") as file:
            books = json.load(file)

            if not isinstance(books, list):
                return []

            # Support old books saved as simple names
            updated_books = []

            for book in books:
                if isinstance(book, str):
                    updated_books.append({
                        "name": book,
                        "priority": "medium"
                    })

                elif (
                    isinstance(book, dict)
                    and isinstance(book.get("name"), str)
                    and book.get("priority") in ["low", "medium", "high"]
                ):
                    updated_books.append(book)

            return updated_books

    except FileNotFoundError:
        return []

    except json.JSONDecodeError:
        print("The books file is empty or invalid.")
        return []


# Show all books
def show_books(books):
    if not books:
        print("\nNo books found!")
        return

    print("\n===================================")
    print("          MY BOOK COLLECTION")
    print("===================================")

    for number, book in enumerate(books, start=1):
        print(f"Book Number : {number}")
        print(f"Book Name   : {book['name']}")
        print(f"Priority    : {book['priority'].upper()}")
        print("-----------------------------------")