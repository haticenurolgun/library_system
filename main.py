

from library import Library

def main():
    my_library = Library()
    my_library.display_info()

    while True:
        print("\n--- Library Management System ---")
        print("1. Display book info")
        print("2. Lend book")
        print("3. Return book")
        print("4. Add new book")
        print("5. Exit")



        choice = input("Please select the action you wish to perform (1-6): ")

        if choice == '1':
            my_library.display_info()

        elif choice == '2':
            try:
                book_id = int(input("Enter the ID of the book you want to lend: "))
                my_library.lend_book(book_id)
            except ValueError:
                print("Invalid entry! Please enter a numeric ID.")

        elif choice == '3':
            try:
                book_id = int(input("Enter the ID of the book you want to return : "))
                my_library.return_book(book_id)
            except ValueError:
                print("Invalid entry! Please enter a numeric ID.")

        elif choice == '4':
            title = input("Enter the book name: ")
            author = input("Enter the author: ")
            try:
                page = int(input("Enter page number: "))
                my_library.add_book(title, author, page)
            except ValueError:
                # Sayfa sayısı için doğru hata mesajı
                print("Invalid entry! Please enter a numeric value for page number.")
        elif choice == '5':
            print("Exiting the library management system. Have a nice day. !")
            break
        else:
            print("Invalid selection. Please enter a number between 1 and 5.")

if __name__ == "__main__":
    main()