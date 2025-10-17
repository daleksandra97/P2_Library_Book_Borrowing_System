#This program should check whether a user can borrow a book from a library.

library_membership = True
overdue_books = False
book_availability = True
borrow_limit_reached = False

if not library_membership:
    print("You do not have an active membership.")
elif overdue_books:
    print("You still have overdue books. Return them before borrowing another.")
elif not book_availability:
    print("The book you have selected is not available at this time.")
elif borrow_limit_reached:
    print("You have exceeded your borrow limit.")
else:
    print("Book available!")

