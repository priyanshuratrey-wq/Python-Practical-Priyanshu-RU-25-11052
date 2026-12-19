# Unit: 3 | Question: 3.3
# OOP library management system

from datetime import date

class Book:
    def __init__(self, isbn, title, author):
        if not Book.valid_isbn(isbn):
            raise ValueError("ISBN must contain 10 or 13 digits.")
        self.isbn = isbn
        self.title = title
        self.author = author
        self.available = True

    @staticmethod
    def valid_isbn(isbn):
        digits = isbn.replace("-", "")
        return digits.isdigit() and len(digits) in (10, 13)

class Member:
    def __init__(self, member_id, name):
        self.member_id = member_id
        self.name = name
        self.borrowed = {}
        self.fine_balance = 0.0

class Library:
    default_loan_days = 14
    borrowing_limit = 3

    def __init__(self):
        self.catalog = {}
        self.members = {}
        self.transactions = []

    @classmethod
    def set_loan_days(cls, days):
        if days <= 0:
            raise ValueError("Loan days must be positive.")
        cls.default_loan_days = days

    def add_book(self, book):
        if book.isbn in self.catalog:
            print("Book ISBN already exists.")
            return
        self.catalog[book.isbn] = book
        print("Book added.")

    def add_member(self, member):
        self.members[member.member_id] = member
        print("Member added.")

    def search(self, keyword):
        matches = [
            b for b in self.catalog.values()
            if keyword.lower() in b.title.lower()
            or keyword.lower() in b.author.lower()
        ]
        for book in matches:
            print(f"{book.isbn} | {book.title} | {book.author} | "
                  f"{'Available' if book.available else 'Issued'}")
        if not matches:
            print("No matching books found.")

    def issue_book(self, isbn, member_id):
        if isbn not in self.catalog or member_id not in self.members:
            print("Book or member not found.")
            return
        book, member = self.catalog[isbn], self.members[member_id]
        if not book.available:
            print("Book is currently unavailable.")
            return
        if len(member.borrowed) >= self.borrowing_limit:
            print("Borrowing limit reached.")
            return
        member.borrowed[isbn] = date.today()
        book.available = False
        self.transactions.append(f"{date.today()}: {member.name} issued {book.title}")
        print("Book issued successfully.")

    def return_book(self, isbn, member_id):
        if member_id not in self.members or isbn not in self.members[member_id].borrowed:
            print("This member has not borrowed that book.")
            return
        member = self.members[member_id]
        issue_date = member.borrowed.pop(isbn)
        days = (date.today() - issue_date).days
        late_days = max(0, days - self.default_loan_days)
        fine = late_days * 2.0
        member.fine_balance += fine
        self.catalog[isbn].available = True
        self.transactions.append(f"{date.today()}: {member.name} returned {self.catalog[isbn].title}")
        print(f"Book returned. Late fine: ₹{fine:.2f}")

library = Library()

while True:
    print("\\n1 Add book 2 Add member 3 Search book")
    print("4 Issue book 5 Return book 6 Set loan days")
    print("7 Show transaction log 0 Exit")
    choice = input("Choice: ").strip()

    try:
        if choice == "0":
            break
        elif choice == "1":
            isbn = input("ISBN (10 or 13 digits): ")
            title = input("Title: ")
            author = input("Author: ")
            library.add_book(Book(isbn, title, author))
        elif choice == "2":
            mid = input("Member ID: ")
            name = input("Member name: ")
            library.add_member(Member(mid, name))
        elif choice == "3":
            library.search(input("Enter title or author: "))
        elif choice == "4":
            library.issue_book(input("ISBN: "), input("Member ID: "))
        elif choice == "5":
            library.return_book(input("ISBN: "), input("Member ID: "))
        elif choice == "6":
            Library.set_loan_days(int(input("New loan period in days: ")))
            print("Loan period updated.")
        elif choice == "7":
            for transaction in library.transactions:
                print(transaction)
        else:
            print("Invalid choice.")
    except ValueError as error:
        print("Input error:", error)
