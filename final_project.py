# Kirill Semenov Final Project 12/14/2026

# Library Book Manager 
# Program helps keep track of books for the library
# The user can add, view, and find books by title
# Delete or save a books in the list into a text file

# Creating dictionary for books
books = {}

# Define function menu and list of action to pick
def menu():
    print()
    print("         Library Book Manager        ")
    print("1. Add a Book")
    print("2. View Books")
    print("3. Find a Book")
    print("4. Delete a Book")
    print("5. Save Books to File")
    print("6. Quit")
    choice = input("Choose an option 1-6: ")
    return choice

# Define function add book, for adding new book into dictionary value
def add_book():
    print()
    title = input("Enter book title: ")
# If statemnt for checking if book already in list
    if title in books:
        print("This book is already in the library")
        return
    author = input("Enter author: ")
# Checking that year is number
    try: 
        year = int(input("Enter year published: "))
    except ValueError: 
        print("Year must be a number, book was not added")
        return
# Storing author and year in dictionary under title
    books[title] = [author, year]
    print(f"{title} was added")

# Define function view books for showing all books
def view_books():
    print()
# If statement if there are no books yet
    if len(books) == 0:
        print("No books in the library")
        return
# Printing header
    print(f"{'Title:':<25} | {'Author:':<20} | {'Year:':<5}")
#Using loop for printing each book
    for title, info in books.items():
        print(f"{title:<25} | {info[0]:<20} | {info[1]:<5}")
# Printing total number of books
    print(f"Total books: {len(books)}")

# Define function find book for seraching specific book by title
def find_book():
    print()
    search = input("Enter title to search: ")
# Using loop for comparing title without caring capital letters
    for title, info in books.items():
        if title.lower() == search.lower():
            print(f"Found: {title} | Author: {info[0]} | Year: {info[1]}")
            return
    print("Book not found")

# Define function delete book for removing book from dictionary
def delete_book():
    print()
    search = input("Enter title to delete: ")

# Using loop for finding the book without capital letters
    for title in books: 
        if title.lower() == search.lower():
            del books[title]
            print(f"{title} was deleted")
            return
    print("Book not found")

# Define function save to file for saving all books into text file
def save_to_file():
    with open("library.txt", "w") as f:
        f.write("Library Books\n")

# Using loop for writing each book in file
        for title, info in books.items():
            f.write(f"{title} | {info[0]} | {info[1]}\n")
        f.write(f"Total books: {len(books)}\n")
    print("Books saved to library.txt")

# Define function load from file for reading saved data about books
def load_from_file():
# Using try in case library.txt does not exist
    try:
        with open("library.txt", "r") as f:
            for line in f:
                parts = line.strip().split(" | ")
# Only lines with 3 parts are books 
                if len(parts) == 3:
                    books[parts[0]] = [parts[1], int(parts[2])]
    except FileNotFoundError:
        print("No saved books yet")


# Define function main where app loads here
def main():
#    load_from_file()
    print("Welcome to the Library Book Manager")


# While loop for showing menu until user quit
    while True: 
        choice = menu()

# If statement for calling function based on user choice
        if choice == "1":
            add_book()
        elif choice == "2":
            view_books()
        elif choice == "3":
            find_book()
        elif choice == "4":
            delete_book()
        elif choice == "5":
            save_to_file()
        elif choice == "6":

# Saving books before quit the program
            save_to_file()
            print("Goodbye")
            break
        else:
            print("Wrong option, try again")

# Calling for main function
main()