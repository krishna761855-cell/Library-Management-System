
import json
import os

FILE = "books.json"

# Load books from file
def load_books():
    if os.path.exists(FILE):
        with open(FILE, "r") as f:
            return json.load(f)
    return []

# Save books to file
def save_books(books):
    with open(FILE, "w") as f:
        json.dump(books, f, indent=4)

# Add new book
def add_book(books):
    book_id = input("Enter Book ID: ")
    
    for book in books:
        if book["id"] == book_id:
            print("Book ID already exists!")
            return

    name = input("Enter Book Name: ")
    author = input("Enter Author Name: ")

    books.append({
        "id": book_id,
        "name": name,
        "author": author,
        "issued_to": ""
    })

    save_books(books)
    print("Book added successfully!")

# Display all books
def display_books(books):
    if not books:
        print("No books available.")
        return

    for book in books:
        status = book["issued_to"] or "Available"
        print(book["id"], book["name"],
              book["author"], status)

# Search book
def search_book(books):
    name = input("Enter book name: ").lower()

    for book in books:
        if name in book["name"].lower():
            print(book)
            return

    print("Book not found!")

# Issue book
def issue_book(books):
    book_id = input("Enter Book ID: ")
    student = input("Enter Student Name: ")

    for book in books:
        if book["id"] == book_id:
            if book["issued_to"]:
                print("Book is already issued!")
            else:
                book["issued_to"] = student
                save_books(books)
                print("Book issued successfully!")
            return

    print("Book not found!")

# Return book
def return_book(books):
    book_id = input("Enter Book ID: ")

    for book in books:
        if book["id"] == book_id:
            if book["issued_to"]:
                book["issued_to"] = ""
                save_books(books)
                print("Book returned successfully!")
            else:
                print("This book was not issued.")
            return

    print("Book not found!")

# Main program
books = load_books()

while True:
    print("\n===== LIBRARY MANAGEMENT SYSTEM =====")
    print("1. Add New Book")
    print("2. Display Books")
    print("3. Search Book")
    print("4. Issue Book")
    print("5. Return Book")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_book(books)
    elif choice == "2":
        display_books(books)
    elif choice == "3":
        search_book(books)
    elif choice == "4":
        issue_book(books)
    elif choice == "5":
        return_book(books)
    elif choice == "6":
        print("Thank you!")
        break
    else:
        print("Invalid choice!")
