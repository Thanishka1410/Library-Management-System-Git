#This is main file 
from book_management.books import (
    add_book,
    display_books,
    search_book,
    update_book,
    delete_book
)

from member_management.borrowing import (
    register_member,
    display_members,
    issue_book,
    return_book,
    display_records
)


while True:
    print("\n===== LIBRARY MANAGEMENT SYSTEM =====")
    print("1. Add Book")
    print("2. Display Books")
    print("3. Search Book")
    print("4. Update Book")
    print("5. Delete Book")
    print("6. Register Member")
    print("7. Display Members")
    print("8. Issue Book")
    print("9. Return Book")
    print("10. Display Borrowing Records")
    print("0. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_book()

    elif choice == "2":
        display_books()

    elif choice == "3":
        search_book()

    elif choice == "4":
        update_book()

    elif choice == "5":
        delete_book()

    elif choice == "6":
        register_member()

    elif choice == "7":
        display_members()

    elif choice == "8":
        issue_book()

    elif choice == "9":
        return_book()

    elif choice == "10":
        display_records()

    elif choice == "0":
        print("Thank you!")
        break

    else:
        print("Invalid choice!")
