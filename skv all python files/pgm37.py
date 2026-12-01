# Parent class
class Publisher:
    def __init__(self, name):
        self.name = name

    def display(self):
        print("Publisher:", self.name)


# Child class
class Book(Publisher):
    def __init__(self, name, title, author):
        Publisher.__init__(self, name)
        self.title = title
        self.author = author


# Derived class
class PythonBook(Book):
    def __init__(self, name, title, author, price, no_of_pages):
        Book.__init__(self, name, title, author)
        self.price = price
        self.no_of_pages = no_of_pages

    # Method overriding
    def display(self):
        print("\n--- Book Details ---")
        print("Publisher:", self.name)
        print("Title:", self.title)
        print("Author:", self.author)
        print("Price:", self.price)
        print("Number of pages:", self.no_of_pages)


# Getting input from user
name = input("Enter Publisher name: ")
title = input("Enter Book title: ")
author = input("Enter Author name: ")
price = float(input("Enter Book price: "))
no_of_pages = int(input("Enter Number of pages: "))

# Creating object
p = PythonBook(name, title, author, price, no_of_pages)

# Calling display method
p.display()