'''
We are done with defining a book's attributes

What do we do with a book?
    -Start Reading a book
    -Finish a book (sometimes)
    -Doodle on a book
    -Throw it at your son of he's misbehaving
    
These are the functions of a book
'''

class Book:
    # contructor
    def __init__(self, inputtedName, inputtedAuth, Genre, inputtedPublisher, x):
        self.Name = inputtedName
        self.Author = inputtedAuth
        self.Publisher = inputtedPublisher
        self.YearOfPub = x
        self.Genre = Genre
    
    # ALWAYS PASS SELF TO A FUNCTION
    def Start(self):
        print(f"You started Reading {self.Name}")
    
    def Throw(self):
        print(f"Harris was just hit by {self.Name}")
        

book1 = Book("LOTR","JRR Tolkein", "Fantasy", "KGM Publications", "1800")
book2 = Book("Shandaar Mobile", "Arbaz Butt", "Motivational", "Shera & Bijli", "2024")

print(book1.Name)

book1.Throw()
book2.Start()
book2.Throw()
    