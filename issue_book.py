from utils import books, issue_books
from datetime import datetime 
def issue():
    book_name = input("Enter book name: ").upper()
    if book_name in books:
        if books[book_name]>0:
            student = input("enter the student's name: ")
            days = int(input("enter the number of days : "))
            books[book_name] -=1
            issue_books[book_name]= {
                "student" : student,
                "issue_date" : datetime.now(),
                "allowed_days" : days
                
            }
            print("book assigned sucessfully")
        else:
            print("book is out of stock")
    else:
        print(" Book is not avialible")
        