
# Day 36 - Library Management System

books = {}

while True:
    print("\n===== LIBRARY MANAGEMENT SYSTEM =====")
    print("1. Add Book")
    print("2. View Books")
    print("3. Borrow Book")
    print("4. Return Book")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        book_id = input("Enter book ID: ")
        book_name = input("Enter book name: ")

        if book_id in books:
            print("Book ID already exists!")
        else:
            books[book_id] = {
                "name": book_name,
                "available": True
            }
            print("Book added successfully!")

    elif choice == "2":
        print("\n===== BOOK LIST =====")

        if not books:
            print("No books available.")
        else:
            for book_id, details in books.items():
                status = "Available" if details["available"] else "Borrowed"

                print("Book ID:", book_id)
                print("Book Name:", details["name"])
                print("Status:", status)
                print("--------------------")

    elif choice == "3":
        book_id = input("Enter book ID to borrow: ")

        if book_id in books:
            if books[book_id]["available"]:
                books[book_id]["available"] = False
                print("Book borrowed successfully!")
            else:
                print("This book is already borrowed.")
        else:
            print("Book not found!")

    elif choice == "4":
        book_id = input("Enter book ID to return: ")

        if book_id in books:
            if not books[book_id]["available"]:
                books[book_id]["available"] = True
                print("Book returned successfully!")
            else:
                print("This book was not borrowed.")
        else:
            print("Book not found!")

    elif choice == "5":
        print("Thank you for using the library system!")
        break

    else:
        print("Invalid choice!")
