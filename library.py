import json
import os

# -------------------- Book Class --------------------
class Book:
    def __init__(self, book_id, title, author, issued=False):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.issued = issued

    def to_dict(self):
        return {
            "id": self.book_id,
            "title": self.title,
            "author": self.author,
            "issued": self.issued
        }


# -------------------- Library Class --------------------
class Library:
    def __init__(self, filename="library.json"):
        self.filename = filename
        self.books = self.load_books()

    def load_books(self):
        if not os.path.exists(self.filename):
            return {}
        with open(self.filename, "r") as file:
            try:
                data = json.load(file)
                return {book["id"]: book for book in data}
            except json.JSONDecodeError:
                return {}

    def save_books(self):
        with open(self.filename, "w") as file:
            json.dump(list(self.books.values()), file, indent=4)

    # -------------------- Add Book --------------------
    def add_book(self, book):
        if book.book_id in self.books:
            print("❌ Book ID already exists!")
            return
        self.books[book.book_id] = book.to_dict()
        self.save_books()
        print("✅ Book added successfully!")

    # -------------------- Search Book --------------------
    def search_book(self, keyword):
        results = []
        for book in self.books.values():
            if keyword.lower() in book["title"].lower() or keyword.lower() in book["author"].lower():
                results.append(book)

        if not results:
            print("❌ No matching books found.")
            return

        print("\n🔍 Search Results:")
        print("-" * 50)
        for b in results:
            status = "Issued" if b["issued"] else "Available"
            print(f"ID: {b['id']} | {b['title']} by {b['author']} | {status}")
        print("-" * 50)

    # -------------------- Issue Book --------------------
    def issue_book(self, book_id):
        if book_id not in self.books:
            print("❌ Book not found!")
            return

        if self.books[book_id]["issued"]:
            print("❌ Book already issued!")
            return

        self.books[book_id]["issued"] = True
        self.save_books()
        print("✅ Book issued successfully!")

    # -------------------- Return Book --------------------
    def return_book(self, book_id):
        if book_id not in self.books:
            print("❌ Book not found!")
            return

        if not self.books[book_id]["issued"]:
            print("❌ Book was not issued!")
            return

        self.books[book_id]["issued"] = False
        self.save_books()
        print("✅ Book returned successfully!")

    # -------------------- Reports --------------------
    def show_report(self):
        total_books = len(self.books)
        issued_books = sum(1 for b in self.books.values() if b["issued"])

        print("\n📊 Library Report")
        print("-" * 30)
        print(f"Total Books  : {total_books}")
        print(f"Issued Books : {issued_books}")
        print(f"Available    : {total_books - issued_books}")
        print("-" * 30)

    # -------------------- List All Books --------------------
    def list_books(self):
        if not self.books:
            print("📂 No books available.")
            return

        print("\n📚 Book Inventory")
        print("-" * 60)
        for b in self.books.values():
            status = "Issued" if b["issued"] else "Available"
            print(f"ID: {b['id']} | {b['title']} by {b['author']} | {status}")
        print("-" * 60)


# -------------------- CLI --------------------
def main():
    library = Library()

    while True:
        print("\n===== Library Book Inventory Manager =====")
        print("1. Add Book")
        print("2. Search Book")
        print("3. Issue Book")
        print("4. Return Book")
        print("5. List All Books")
        print("6. Report")
        print("7. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            book_id = input("Enter Book ID: ")
            title = input("Enter Title: ")
            author = input("Enter Author: ")
            book = Book(book_id, title, author)
            library.add_book(book)

        elif choice == "2":
            keyword = input("Enter title/author to search: ")
            library.search_book(keyword)

        elif choice == "3":
            book_id = input("Enter Book ID to issue: ")
            library.issue_book(book_id)

        elif choice == "4":
            book_id = input("Enter Book ID to return: ")
            library.return_book(book_id)

        elif choice == "5":
            library.list_books()

        elif choice == "6":
            library.show_report()

        elif choice == "7":
            print("👋 Exiting program...")
            break

        else:
            print("❌ Invalid choice! Try again.")


# -------------------- Run --------------------
if __name__ == "__main__":
    main()