class Book:
    def __init__(self, title, author, ISBN):
        self.__title = title
        self.__author = author
        self.__ISBN = ISBN
        self.__available = True

    # Getter methods using @property
    @property
    def title(self):
        return self.__title

    @property
    def author(self):
        return self.__author

    @property
    def ISBN(self):
        return self.__ISBN

    @property
    def available(self):
        return self.__available

    @available.setter
    def available(self, status):
        self.__available = status

    def __str__(self):
        status = "Available" if self.__available else "Not Available"
        return f"{self.__title} by {self.__author} (ISBN: {self.__ISBN}) - {status}"


class Member:
    def __init__(self, name, member_id):
        self.__name = name
        self.__member_id = member_id
        self.__borrowed_books = []
        print(f"new member {name}-{member_id} Created")

    # Getter methods
    @property
    def name(self):
        return self.__name

    @property
    def member_id(self):
        return self.__member_id

    @property
    def borrowed_books(self):
        return self.__borrowed_books

    def borrow_book(self, book):
        self.__borrowed_books.append(book)

    def return_book(self, book):
        if book in self.__borrowed_books:
            self.__borrowed_books.remove(book)


class Library:
    def __init__(self):
        self.__books = []

    def add_book(self, book):
        self.__books.append(book)
        print(f"Book : '{book.title}' added to library.")

    def remove_book(self, ISBN):
        for book in self.__books:
            if book.ISBN == ISBN:
                self.__books.remove(book)
                print(f"Book :'{book.title}' removed from library.")
                return
            else:
                print("Book not found!")

    def lend_book(self, member, ISBN):
        for book in self.__books:
            if book.ISBN == ISBN:
                if book.available:
                    book.available = False
                    member.borrow_book(book)
                    print(f"Book '{book.title}' lent to {member.name}.")
                    return
                else:
                    print(f"Book '{book.title}' is already borrowed.")
                    return
        print("Book not available or not found!")

    def return_book(self, member, ISBN):
        for book in member.borrowed_books:
            if book.ISBN == ISBN:
                book.available = True
                member.return_book(book)
                print(f"Book '{book.title}' returned by {member.name}.")
                return
        print("Book not found in member's borrowed list!")

    def search_book(self, ISBN):
     for book in self.__books:
        if book.ISBN == ISBN:
            print(f"Book found: {book.title} by {book.author}, Available: {book.available}")
            return  
    print("Book not found.")




#Main method  
if __name__ == "__main__":
    library = Library()

    # BOOKS
    book1 = Book("The Great Gatsby", "F. Scott Fitzgerald", "12345")
    book2 = Book("1984", "George Orwell", "67890")
    book3 = Book("Growth Driven Test", "Pradeep Soundararajan", "9820")

    # Adding books to library
    library.add_book(book1)
    library.add_book(book2)
    library.add_book(book3)

    #Creating members
    member1 =Member("Ujitha", "U001")
    member2=Member("Lokeswari","L002")
    member3=Member("Hari Krishna","H003")

    # Lend and return books
    library.lend_book(member1, "12345")
    library.return_book(member1, "12345")

    # Search for a book
    library.search_book("920")
        