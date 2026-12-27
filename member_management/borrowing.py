import json
import os

BOOK_FILE = os.path.join("data", "books.json")
MEMBER_FILE = os.path.join("data", "members.json")
BORROW_FILE = os.path.join("data", "borrowing.json")


def load_data(filename):
    if not os.path.exists(filename):
        return []

    with open(filename, "r") as file:
        return json.load(file)


def save_data(filename, data):
    with open(filename, "w") as file:
        json.dump(data, file, indent=4)


# 1. Register a member
def register_member():
    members = load_data(MEMBER_FILE)

    member_id = input("Enter Member ID: ")

    if any(m["id"] == member_id for m in members):
        print("Member ID already exists!")
        return

    name = input("Enter Student Name: ")

    member = {
        "id": member_id,
        "name": name
    }

    members.append(member)
    save_data(MEMBER_FILE, members)

    print("Member registered successfully!")


# 2. Display members
def display_members():
    members = load_data(MEMBER_FILE)

    for member in members:
        print(member)


# 3. Issue a book
def issue_book():
    books = load_data(BOOK_FILE)
    members = load_data(MEMBER_FILE)
    records = load_data(BORROW_FILE)

    book_id = input("Enter Book ID: ")
    member_id = input("Enter Member ID: ")

    book = next(
        (b for b in books if b["id"] == book_id), None
    )

    member = next(
        (m for m in members if m["id"] == member_id), None
    )

    if book is None:
        print("Book not found!")
        return

    if member is None:
        print("Member not found!")
        return

    if not book["available"]:
        print("Book is already borrowed!")
        return

    book["available"] = False

    record = {
        "book_id": book_id,
        "member_id": member_id,
        "status": "Borrowed"
    }

    records.append(record)

    save_data(BOOK_FILE, books)
    save_data(BORROW_FILE, records)

    print("Book issued successfully!")


# 4. Return a book
def return_book():
    books = load_data(BOOK_FILE)
    records = load_data(BORROW_FILE)

    book_id = input("Enter Book ID to return: ")

    for record in records:
        if record["book_id"] == book_id and record["status"] == "Borrowed":

            book = next(
                (b for b in books if b["id"] == book_id), None
            )

            if book is None:
                print("Book record not found!")
                return

            book["available"] = True
            record["status"] = "Returned"

            save_data(BOOK_FILE, books)
            save_data(BORROW_FILE, records)

            print("Book returned successfully!")
            return

    print("No active borrowing record found!")


# 5. Display borrowing records
def display_records():
    records = load_data(BORROW_FILE)

    if not records:
        print("No borrowing records.")
        return

    for record in records:
        print(record)