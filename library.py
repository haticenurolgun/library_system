from book import Book

class Library:

    def __init__(self):
        self.next_id = 1
        self.books = []
        self.add_book("Suç ve Ceza", "Fyodor Dostoyevski", 672)
        self.add_book("Yabancı", "Albert Camus", 112)
        self.add_book("1984", "George Orwell", 328)
        print("Library system started")

    def display_info(self):
        """Lists all books in the library and their statuses"""
        if not self.books:
            print("There is no book in library")
            return

        print("====Books in the library====")
        for item in self.books:

            print(f"ID:{item.book_id}\nTitle:{item.title}\nAuthor:{item.author}\nPage:{item.page_num}\nStatus:{item.statement}\n")
        print("============================")

    def add_book(self, title, author, page):
        new_book = Book(self.next_id, title, author, page)
        self.books.append(new_book)

        print(f"'{title}' is successfully added to library. ID: {self.next_id}")
        self.next_id += 1

    def lend_book(self, book_id):
        """Finds the book with the given ID and updates its statement to 'loaned'."""
        for book in self.books:

            if book.book_id == book_id:

                if book.statement == "available":
                    book.statement = "loaned"
                    print(f"The book '{book.title}' is loaned successfully.")
                    return
                else:
                    print(f"Error: '{book.title}' is not available. Already loaned")
                    return
        print(f"Error: Book with ID {book_id} cannot be found in the library.")

    def return_book(self, book_id):
        for book in self.books:

            if book.book_id == book_id:

                if book.statement == "loaned":
                    book.statement = "available"
                    print("Book returned successfully.")
                    return
                else:
                    print(f"Error: The book '{book.title}' is already in the library.")
                    return
        print(f"Error: Book with ID {book_id} cannot be found in the library.")