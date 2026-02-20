# ==============================
# library.py
# ==============================

books = []
members = []
issues = []
waitlist = []


def add_book(isbn, title, author, genre, copies):
    for book in books:
        if book['isbn'] == isbn:
            print("Book already exists!")
            return
    books.append({
        'isbn': isbn,
        'title': title,
        'author': author,
        'genre': genre,
        'copies': copies,
        'issued_count': 0
    })
    print("Book added successfully!")


def register_member(member_id, name):
    for member in members:
        if member['member_id'] == member_id:
            print("Member already registered!")
            return
    members.append({
        'member_id': member_id,
        'name': name,
        'issued_books': [],
        'fine': 0
    })
    print("Member registered successfully!")


def issue_book(member_id, isbn):
    for book in books:
        if book['isbn'] == isbn:
            if book['copies'] > 0:
                book['copies'] -= 1
                book['issued_count'] += 1
                for member in members:
                    if member['member_id'] == member_id:
                        member['issued_books'].append(isbn)
                        issues.append({
                            'member_id': member_id,
                            'isbn': isbn,
                            'issue_date': 1
                        })
                        print("Book issued successfully!")
                        return
                print("Member not found!")
                return
            else:
                print("No copies left.")
                return
    print("Book not found!")


def return_book(member_id, isbn, return_date):
    for issue in issues:
        if issue['member_id'] == member_id and issue['isbn'] == isbn:
            fine = calculate_fine(issue['issue_date'], return_date)
            for member in members:
                if member['member_id'] == member_id:
                    member['fine'] += fine
                    member['issued_books'].remove(isbn)
            for book in books:
                if book['isbn'] == isbn:
                    book['copies'] += 1
            issues.remove(issue)
            print("Book returned successfully!")
            print("Fine:", fine)
            return
    print("This book was not issued by this member!")


def calculate_fine(issue_date, return_date):
    days = return_date - issue_date
    if days > 7:
        return (days - 7) * 10
    return 0


def add_to_waitlist(member_id, isbn):
    for entry in waitlist:
        if entry['member_id'] == member_id and entry['isbn'] == isbn:
            print("Already in waitlist!")
            return
    waitlist.append({
        'member_id': member_id,
        'isbn': isbn
    })
    print("Added to waitlist.")


def view_member_summary(member_id):
    for member in members:
        if member['member_id'] == member_id:
            print("=== MEMBER SUMMARY ===")
            print("Member:", member['name'], f"({member_id})")
            print("Books Issued:", len(member['issued_books']))
            print("Pending Fine:", member['fine'])
            return
    print("Member not found!")


def get_popular_books():
    print("=== Popular Books ===")
    sorted_books = sorted(books, key=lambda x: x['issued_count'], reverse=True)
    for book in sorted_books:
        print(book['title'], "- Issued", book['issued_count'], "times")


def view_all_books():
    print("=== Library Books ===")
    for book in books:
        print(book['title'], "| Copies:", book['copies'])
