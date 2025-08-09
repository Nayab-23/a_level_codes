

'''
What are Objects?

A book in general is a class of object

Attributes of a book:

    Name: Can't Hurt Me
    Author: David Goggins
    Genre: Biography
    Publisher: Lioncrest Publishing
    
    Name: Three Hours
    Author: Roslund Anders
    Genre: Thriller
    Publisher: Riverrun
    YearOfPub


Harry Poter, C++ for Everyone, LOTR, Kite Runner
These are all books with varying attributes

Book is a class of objects, within which Harry Potter is an object that belongs to that class
 



We have to define a class as a template
    Using the said template, we can create multiple objects
'''

class Book:
    # contructor
    def __init__(self, inputtedName, inputtedAuth, Genre, inputtedPublisher, x):
        self.Name = inputtedName
        self.Author = inputtedAuth
        self.Publisher = inputtedPublisher
        self.YearOfPub = x
        self.Genre = Genre
        
        
# NOW ORDER MATTERS
book1 = Book("LOTR","JRR Tolkein", "Fantasy", "KGM Publications", "1800")
book2 = Book("Shandaar Mobile", "Arbaz Butt", "Motivational", "Shera & Bijli", "2024")

print(book1.Name)