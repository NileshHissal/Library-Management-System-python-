class Book:
    def __init__(self, book_id, title, author, quantity):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.quantity = quantity  # Available quantity of the book

    def display_book_info(self):
        print(f"ID: {self.book_id}, Title: {self.title}, Author: {self.author}, Available Quantity: {self.quantity}")

    def check_availability(self):
        return self.quantity > 0

    def update_quantity(self, quantity):
        self.quantity += quantity


class User:
    def __init__(self, user_id, name):
        self.user_id = user_id
        self.name = name
        self.borrowed_books = []  # List to store borrowed books

    def borrow_book(self, book):
        if book.check_availability():
            self.borrowed_books.append(book)
            book.update_quantity(-1)  # Decrease the quantity
            print(f"{self.name} has borrowed '{book.title}'")
        else:
            print(f"Sorry, '{book.title}' is not available for borrowing.")

    def return_book(self, book):
        if book in self.borrowed_books:
            self.borrowed_books.remove(book)
            book.update_quantity(1)  # Increase the quantity
            print(f"{self.name} has returned '{book.title}'")
        else:
            print(f"{self.name} does not have '{book.title}' borrowed.")

    def view_borrowed_books(self):
        if self.borrowed_books:
            print(f"{self.name}'s Borrowed Books:")
            for book in self.borrowed_books:
                print(f" - {book.title}")
        else:
            print(f"{self.name} has not borrowed any books.")


class Library:
    def __init__(self):
        self.books = []  # Store all books
        self.users = []  # Store all users

    def add_book(self, book):
        self.books.append(book)

    def register_user(self, user):
        if any(u.user_id == user.user_id for u in self.users):
            print("User with this ID already exists.")
            return
        self.users.append(user)
        print(f"User {user.name} registered successfully.")

    def search_book_by_title(self, title):
        return [book for book in self.books if title.lower() in book.title.lower()]

    def list_books(self):
        if self.books:
            print("Books in the Library:")
            for book in self.books:
                book.display_book_info()
        else:
            print("No books available.")

def main():
    library = Library()

    # Sample books
    library.add_book(Book(1, "Harry Potter and the Philosopher's Stone", "J.K. Rowling", 5))
    library.add_book(Book(2, "The Hobbit", "J.R.R. Tolkien", 3))
    library.add_book(Book(3, "1984", "George Orwell", 2))

    # Sample users
    library.register_user(User(1, "Nilesh"))
    library.register_user(User(2, "Rahul"))

    while True:
        print("\nLibrary System Menu")
        print("1. List books")
        print("2. Search book by title")
        print("3. Borrow book")
        print("4. Return book")
        print("5. View borrowed books")
        print("6. Add user")
        print("7. Exit")

        choice = input("Enter choice: ")

        if choice == '1':
            library.list_books()
        elif choice == '2':
            title = input("Enter book title to search: ")
            found_books = library.search_book_by_title(title)
            if found_books:
                for book in found_books:
                    book.display_book_info()
            else:
                print("No books found.")
        elif choice == '3':
            user_id = int(input("Enter your user ID: "))
            book_id = int(input("Enter book ID to borrow: "))
            user = next((u for u in library.users if u.user_id == user_id), None)
            book = next((b for b in library.books if b.book_id == book_id), None)
            if user and book:
                user.borrow_book(book)
            else:
                print("Invalid user or book ID.")
        elif choice == '4':
            user_id = int(input("Enter your user ID: "))
            book_id = int(input("Enter book ID to return: "))
            user = next((u for u in library.users if u.user_id == user_id), None)
            book = next((b for b in library.books if b.book_id == book_id), None)
            if user and book:
                user.return_book(book)
            else:
                print("Invalid user or book ID.")
        elif choice == '5':
            user_id = int(input("Enter your user ID to view borrowed books: "))
            user = next((u for u in library.users if u.user_id == user_id), None)
            if user:
                user.view_borrowed_books()
            else:
                print("Invalid user ID.")
        elif choice == '6':
            user_id = int(input("Enter new user ID: "))
            name = input("Enter new user name: ")
            library.register_user(User(user_id, name))
        elif choice == '7':
            print("Exiting. Goodbye!")
            break
        else:
            print("Invalid choice, try again.")

if __name__ == "__main__":
    main()
