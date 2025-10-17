# P2_Library_Book_Borrowing_System

## Description
This project simulates a basic book borrowing system using Python and boolean logic.  
The script checks whether a user is allowed to borrow a book based on a series of conditions, such as:

- Active library membership
- No overdue books
- Book availability
- Borrowing limit

The project is written in Python alone and is solely aimed at practicing boolean expressions and conditional logic/priority.

## Priority logic for borrowing books

The borrowing conditions are evaluated in the following order (one at a time):

1. **Library Membership**
   - Users without an active membership are prohibited from viewing books.
2. **Overdue Books**
   - Users with overdue books must return them before borrowing new ones.
3. **Book Availability**
   - If the book is currently unavailable, borrowing is not possible.
4. **Borrowing Limit**
   - Users who have reached their borrow limit are denied access until they return some books.

The reason why I have used elif and not just ifs is because I was creating a user flow. I needed the script to check one condition at a time.

### Condition priority order reasoning:
This order is intentional and based on my realistic comprehension of how an app like this should actually work:

1. The first and foremost important aspect is the membership. Without a membership, you shouldn't even be able to select or view any books at all.
2. The second most important thing in my opinion is the overdue book count. If you have overdue books, you should not be allowed to borrow another one. The reason why I chose this before the book availability is because in my opinion, it might "nudge" them in the right direction and have them return some books in order to check the availability for the book that they want. 
3. I placed the borrow limit after the book availability because it might as well push some people into returning some books that they hold onto. Considering the amount of books they hold into their possession, they might not even finish reading all of them - resulting into possible overdues. The fact that they can see that the book they are currently interested in is available... =  possible user POV: "oh? I can't borrow it..? borrow limit exceeded..? I might as well return the ones that I won't read anyway and get the one that I really want right now."

## How to Run

1. Make sure you have Python 3 installed.
2. Open your editor / terminal / cmd.
3. Run the script.
