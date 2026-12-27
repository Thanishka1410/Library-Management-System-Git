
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


# 3. Search book by ID
def search_book():
    books = load_books()
    book_id = input("Enter Book ID to search: ")

    for book in books:
        if book["id"] == book_id:
            print("Book found:", book)
            return

    print("Book not found!")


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
