from utils import books
def show():
    if len(books)==0:   print("Book not available")
    else:
        for name, details in books.items():

            print(f"Book Name : {name}, Details : {details}")