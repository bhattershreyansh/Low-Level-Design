from __future__ import annotations
from enum import Enum
from datetime import date, timedelta


class User : 
    def __init__(self,name,age) :
        self.name = name
        self.age = age

class Member(User) :
    MAX_BOOKS = 5 
    def __init__(self,name,age,member_id) :
        super().__init__(name,age)
        self.member_id = member_id
        self.active_loans = []
    
    def can_borrow(self) : 
        return len(self.active_loans) < self.MAX_BOOKS
    
    def return_book(self, loan : Loan) :
        if loan in self.active_loans : 
            self.active_loans.remove(loan)
        else :
            raise Exception("You never had this book")
        

class Librarian(User) :
    def __init__(self,name,age,emp_id) :
        super().__init__(name,age)
        self.emp_id = emp_id

class Book :
    def __init__(self,book_id,title,author) :
        self.book_id = book_id
        self.title = title
        self.author = author
        self.copies = []

class BookCopy :

    def __init__(self,book : Book , copy_id) :
        self.book = book
        self.copy_id = copy_id
        self.status = BookStatus.AVAILABLE

    def can_borrow_book(self) : 
        return self.status==BookStatus.AVAILABLE
    
    def borrow(self) :
        self.status = BookStatus.BORROWED
        
    def return_book(self) :
        self.status = BookStatus.AVAILABLE

class Loan() :
    FINE_PER_DAY = 2
    DEFAULT_LOAN_DAYS = 14
    def __init__(self,member:Member, book:BookCopy, borrow_date,loan_date : int = DEFAULT_LOAN_DAYS) :
        self.member = member
        self.book = book
        self.return_date = None
        self.borrow_date = borrow_date or date.today()
        self.due_date = self.borrow_date + timedelta(days=loan_date)

    def mark_as_returned(self,return_date : date = None) : 
        self.return_date  = return_date or date.today()
        self.book.status = BookStatus.AVAILABLE


    def calculate_fine(self) :
        effective_date = self.return_date or date.today()
        if effective_date <= self.due_date : 
            return 0
        else :
            return self.FINE_PER_DAY * (effective_date - self.due_date).days


class Library() :
    def __init__(self, books:list[Book], users : list[User], due_days = 14) :
        self.books = books if books is not None else []
        self.users = users if users is not None else []
        self.due_days = due_days
        self.loans = []

    def borrow_book(self, member: Member, book: BookCopy):

        if not member.can_borrow():
            raise Exception("Borrow limit reached.")

        if not book.can_borrow_book():
            raise Exception("Book unavailable.")

        loan = Loan(member, book, date.today(), self.due_days)

        member.active_loans.append(loan)
        self.loans.append(loan)

        book.status = BookStatus.BORROWED
    
    def add_book(self,book: Book) : 
        self.books.append(book)
    
    def add_user(self,user:User) : 
        self.users.append(user)
    
    def remove_book(self,book:Book) : 
        if book in self.books: 
            self.books.remove(book)
        else :
            raise Exception ( "The book you are trying to remove is not present in the library" ) 
    
    def remove_user(self,user:User) : 
        if user in self.users: 
            self.users.remove(user)
        else :
            raise Exception ( "The user you are trying to remove is not present in the library" ) 
    
    def return_book(self,loan : Loan) : 
        if loan not in self.loans :
            raise Exception("Loan not found")
        loan.mark_as_returned()
        loan.member.return_book(loan)
        fine = loan.calculate_fine()
        return fine

class BookStatus(Enum):
    AVAILABLE = 1
    BORROWED = 2
    LOST = 3
    DAMAGED = 4

# 1. Setup Library & Admin
library = Library(books=[], users=[])
member = Member(name="Alice", age=25, member_id="M101")
book = Book(book_id="B001", title="Clean Code", author="Robert Martin")
copy1 = BookCopy(book=book, copy_id="C101")

# 2. Add Entities
library.add_user(member)
library.add_book(book)

# 3. Borrow Book
library.borrow_book(member, copy1)
print(f"Book Status: {copy1.status}")          
print(f"Active Loans: {len(member.active_loans)}") 

# 4. Return Book
loan = member.active_loans[0]
fine = library.return_book(loan)
print(f"Fine: ${fine}")                       
print(f"Book Status: {copy1.status}")         



