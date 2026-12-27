
import json
import os

FILE = os.path.join("data", "books.json")


def load_books():
    if not os.path.exists(FILE):
        return []

    with open(FILE, "r") as file:
        return json.load(file)


def save_books(books):
    with open(FILE, "w") as file:
        json.dump(books, file, indent=4)


# 1. Add a new book
def add_book():
    books = load_books()

    book_id = input("Enter Book ID: ")

    if any(book["id"] == book_id for book in books):
        print("Book ID already exists!")
        return

    title = input("Enter Book Title: ")
    author = input("Enter Author Name: ")

    book = {
        "id": book_id,
        "title": title,
        "author": author,
        "available": True
    }

    books.append(book)
    save_books(books)

    print("Book added successfully!")


# 2. Display all books
def display_books():
    books = load_books()

    if not books:
        print("No books available.")
        return

    for book in books:
        print(book)


# 3. Search books by title or author
def search_book():
    books = load_books()

    if not books:
        print("No books available.")
        return

    search_text = input("Enter book title or author name: ").strip().lower()

    if not search_text:
        print("Please enter a search term!")
        return

    matching_books = []

    for book in books:
        title = book.get("title", "").lower()
        author = book.get("author", "").lower()

        if search_text in title or search_text in author:
            matching_books.append(book)

    if matching_books:
        print("\nMatching books found:")

        for book in matching_books:
            print("-------------------------")
            print("Book ID:", book["id"])
            print("Title:", book["title"])
            print("Author:", book["author"])
            print("Available:", book["available"])
    else:
        print("No books found matching your search!")

# 4. Update book details
def update_book():
    books = load_books()
    book_id = input("Enter Book ID to update: ")

    for book in books:
        if book["id"] == book_id:
            book["title"] = input("Enter new title: ")
            book["author"] = input("Enter new author: ")

            save_books(books)
            print("Book updated successfully!")
            return

    print("Book not found!")


# 5. Delete book
def delete_book():
    books = load_books()
    book_id = input("Enter Book ID to delete: ")

    for book in books:
        if book["id"] == book_id:
            if not book["available"]:
                print("Cannot delete a borrowed book!")
                return

            books.remove(book)
            save_books(books)
            print("Book deleted successfully!")
            return

    print("Book not found!")
