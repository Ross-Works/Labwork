# Books details are stored as [harry_potter, lord_of_rings, harry_potter, ...]
# Find the position of first occurrence of harry_potter

book_details = ['the_vibe', 'harry_potter', 'lord_of_rings', 'harry_potter', 'the_magician']
# Find the position of first occurrence of harry_potter
find_book = book_details.index('harry_potter')
print(f"The first occurence of harry_potter is at {find_book}")

# Remove the first occurrence of harry_potter and display the list
book_details.remove("harry_potter")
print(book_details)

# Ask user for a book name and check if its present in list
book_name = input("Enter the book name you want to check:").lower()
check = book_name in book_details
print(check)

# Add the_hobbit to the end of list and display it
book_details.append("the_hobbit")
print(book_details)

# Insert game_of_thrones at index 2 and display the list

book_details.insert(2,"game_of_thrones")
print(book_details)

# Count and display how book for lord_of_rings is present in the list
count_lord = book_details.count("lord_of_rings")
print(f"The lord of rings book is present {count_lord} times")

# Remove book from 2nd position. Display removed book and original list
remove_book = book_details.pop(1)
print(f"Removed book is {remove_book}")
print(f"Book list after removing is {book_details}")

# Display the total number of books in the list

count_books = len(book_details)
print(f"The total number of books in the list is {count_books}")

# Display all books of list seperated by comma
display_books = ", ".join(book_details)
print(display_books)

# Assign book_2 as [math, science, history]. Add all books from it to above list and display.
book_2 = ["math", "science", "history"]
book_details.extend(book_2)
print(book_details)

# Sort the list in descending order based on length of book name and display result.
book_details.sort(key=len , reverse=True)
print(book_details)