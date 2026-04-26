from utils import issue_books, books
from datetime import datetime

def return_book():
    book_name = input("Enter book name: ").upper()
    
    if book_name in issue_books:
        record = issue_books[book_name]
        
        return_date = datetime.now()
        issue_date = record["issue_date"]
        allowed_days = record["allowed_days"]
        
        days_used = (return_date - issue_date).days
        
        fine = 0
        
        if days_used > allowed_days:
            extra_days = days_used - allowed_days
            
            for day in range(1, extra_days + 1):
                week = (day // 7) + 1
                fine += 10 * week
        
        # increase book count
        books[book_name] += 1
        
        # remove record
        del issue_books[book_name]
        
        print(" Book returned successfully")
        print(f" Days used: {days_used}")
        print(f" Fine: ₹{fine}")
        
    else:
        print(" No record found for this book")
