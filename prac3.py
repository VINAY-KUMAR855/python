'''class hii:
    a=0
    def __init__(self,var):
       hii.a += 1
       self.var=var
       print("object value is: ", var)
       print("class variable is:",hii.a)


obj1=hii(20)
obj2=hii(23)
obj3=hii(24) '''

class Library:
    def __init__(self):
        self.books = []

    def add_book(self, book_name):
        self.books.append(book_name)
        print(f'Book "{book_name}" added to the library.')

    def remove_book(self, book_name):
        if book_name in self.books:
            self.books.remove(book_name)
            print(f'Book "{book_name}" removed from the library.')
        else:
            print("Book not found.")

    def display_books(self):
        if self.books:
            print("Available books:")
            for book in self.books:
                print(f"- {book}")
        else:
            print("No books available.")

library = Library()
library.add_book("Rich Dad Poor Dad")
library.add_book("Think and Grow Rich")
library.display_books()
library.remove_book("Think and Grow Rich")
library.display_books()

