from utils import books

def add():
    book_name = input("Enter the Book name to add: ").upper()
    count = int(input("enter the no of copies: "))
    if book_name in books :
        books[book_name] += count
    else:
        books[book_name] = count
    print(f"{book_name} added with {books[book_name]}copies")