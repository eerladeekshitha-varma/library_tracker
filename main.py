# ==============================
# main.py
# ==============================

from library import (
    add_book,
    register_member,
    issue_book,
    return_book,
    calculate_fine,
    add_to_waitlist,
    view_member_summary,
    get_popular_books,
    view_all_books
)


def main():
    print("=" * 50)
    print("READIFY - Simple Library Tracker")
    print("=" * 50)

    while True:
        print("""
1. Add New Book
2. Register Member
3. Issue Book
4. Return Book
5. Add Member to Waitlist
6. View Member Summary
7. View Popular Books
8. View All Books
9. Exit
""")

        choice = int(input("Enter your choice: "))

        if choice == 9:
            break

        elif choice == 1:
            isbn = input("ISBN: ")
            title = input("Title: ")
            author = input("Author: ")
            genre = input("Genre: ")
            copies = int(input("Copies: "))
            add_book(isbn, title, author, genre, copies)

        elif choice == 2:
            member_id = input("Member ID: ")
            name = input("Name: ")
            register_member(member_id, name)

        elif choice == 3:
            member_id = input("Member ID: ")
            isbn = input("ISBN: ")
            issue_book(member_id, isbn)

        elif choice == 4:
            member_id = input("Member ID: ")
            isbn = input("ISBN: ")
            return_date = int(input("Return day number: "))
            return_book(member_id, isbn, return_date)

        elif choice == 5:
            member_id = input("Member ID: ")
            isbn = input("ISBN: ")
            add_to_waitlist(member_id, isbn)

        elif choice == 6:
            member_id = input("Member ID: ")
            view_member_summary(member_id)

        elif choice == 7:
            get_popular_books()

        elif choice == 8:
            view_all_books()

        else:
            print("Invalid choice!")


if __name__ == "__main__":
    main()
