
from books import load_books, save_books, show_books


def show_intro():
    print("==============================")
    print("     MYSTERY ESCAPE GAME")
    print("==============================")
    print()
    print("You wake up in a locked room.")
    print("You need to find a way to escape.")
    print()


def play_room():
    has_key = False

    while True:
        print()
        print("What do you want to do?")
        print("1. Check the door")
        print("2. Look under the table")
        print("3. Look at the window")

        choice = input("Choose 1, 2, or 3: ")

        if choice == "1":
            if has_key:
                print()
                print("You use the key.")
                print("The door opens!")
                print("You escaped the room!")
                return
            else:
                print()
                print("The door is locked.")

        elif choice == "2":
            if has_key:
                print()
                print("There is nothing else under the table.")
            else:
                print()
                print("You found a small key!")
                has_key = True

        elif choice == "3":
            print()
            print("The window is too high to reach.")

        else:
            print()
            print("Invalid choice!")


# Add a new book
def add_book(books):
    book_name = input("Enter book name: ").strip()

    if not book_name:
        print("Book name cannot be empty!")
        return

    priority = input(
        "Enter priority (low/medium/high): "
    ).strip().lower()

    while priority not in ["low", "medium", "high"]:
        print("Invalid priority!")
        priority = input(
            "Enter priority (low/medium/high): "
        ).strip().lower()

    book = {
        "name": book_name,
        "priority": priority
    }

    books.append(book)

    save_books(books)

    print("Book added successfully!")


# Book Manager menu
def book_manager():
    books = load_books()

    while True:
        print()
        print("==============================")
        print("      PERSONAL BOOK MANAGER")
        print("==============================")
        print("1. Add a book")
        print("2. Show books")
        print("3. Back to main menu")

        choice = input("Choose an option: ")

        if choice == "1":
            add_book(books)

        elif choice == "2":
            show_books(books)

        elif choice == "3":
            break

        else:
            print("Invalid choice!")


# Main menu
def main():
    while True:
        print()
        print("==============================")
        print("          MAIN MENU")
        print("==============================")
        print("1. Play Mystery Escape Game")
        print("2. Personal Book Manager")
        print("3. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            show_intro()
            play_room()

        elif choice == "2":
            book_manager()

        elif choice == "3":
            print("Goodbye!")
            break

        else:
            print("Invalid choice!")


if __name__ == "__main__":
    main()
