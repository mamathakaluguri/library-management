# Library Management System

def add_book():
    book = input("Enter book name:python basics ")

    with open("books.txt", "a") as f:
        f.write(book + "\n")

    print("Book added successfully!")


def view_books():
    print("\nAvailable Books:")

    with open("books.txt", "r") as f:
        books = f.readlines()

        for book in books:
            print(book.strip())


def search_book():
    search = input("Enter book name:python basics ")

    with open("books.txt", "r") as f:
        books = f.read()

        if search in books:
            print("Book found!")
        else:
            print("Book not found!")


def issue_book():
    book_name = input("Enter book name:python basics ")
    student_name = input("Enter student name: mamatha")

    with open("books.txt", "r") as f:
        books = f.read().splitlines()

    if book_name not in books:
        print("Book does not exist!")
        return

    with open("issued_books.txt", "r") as f:
        issued = f.read()

    if book_name in issued:
        print("Book already issued!")
        return

    with open("issued_books.txt", "a") as f:
        f.write(f"{book_name} - {student_name}\n")

    print("Book issued successfully!")


def return_book():
    book_name = input("Enter book name to return: python basics")

    with open("issued_books.txt", "r") as f:
        lines = f.readlines()

    with open("issued_books.txt", "w") as f:
        found = False

        for line in lines:
            if book_name not in line:
                f.write(line)
            else:
                found = True

    if found:
        print("Book returned successfully!")
    else:
        print("Book not issued!")


while True:

    print("\n===== LIBRARY MANAGEMENT SYSTEM =====")
    print("1. Add Book")
    print("2. View Books")
    print("3. Search Book")
    print("4. Issue Book")
    print("5. Return Book")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_book()

    elif choice == "2":
        view_books()

    elif choice == "3":
        search_book()

    elif choice == "4":
        issue_book()

    elif choice == "5":
        return_book()

    elif choice == "6":
        print("Thank you!")
        break

    else:
        print("Invalid choice!")